# Testes automatizados da API da Distribuidora Vetor

# Como executar os testes: python manage.py test
# O Django cria e remove automaticamente um banco temporário, preservando os dados reais

# Função que devolve o model de usuário do Django (usado para criar um usuário de teste)
from django.contrib.auth import get_user_model
# Códigos de status HTTP com nomes legíveis (ex.: status.HTTP_201_CREATED)
from rest_framework import status
# Função que codifica caminhos de URL sem alterar as barras
from urllib.parse import quote
# Model dos tokens de login da API
from rest_framework.authtoken.models import Token
# Classe base dos testes de API: já traz um cliente HTTP de testes (self.client)
from rest_framework.test import APITestCase

from .models import Cliente, Vendedor

# Endereços da API
URL_TOKEN = '/api/auth/token/'
URL_VENDEDORES = '/api/vendedores/'
URL_CLIENTES = '/api/clientes/'

# Senha do usuário fictício criado só para os testes
SENHA_TESTE = 'teste123'


class BaseAPITestCase(APITestCase):
# Dados e funções comuns a todos os testes

    def setUp(self):
        # setUp roda antes de cada teste (os dados são criados do zero a cada vez)
        self.usuario = get_user_model().objects.create_user(
            username='tester', password=SENHA_TESTE
        )
        self.token = Token.objects.create(user=self.usuario)
        self.vendedor = Vendedor.objects.create(nome_vendedor='Bruno Almeida')
        self.vendedor2 = Vendedor.objects.create(nome_vendedor='Camila Torres')

    def autenticar(self):
        # Envia o token em todas as próximas requisições, como um usuário logado
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {self.token.key}')

    def dados_cliente(self, **campos):
        # Dados válidos de um cliente, no formato que o ETL entrega e a API recebe (JSON):
        # Qualquer campo pode ser trocado: dados_cliente(razao_social='Outro nome')
        dados = {
            'id_cliente': 'CLI0100',
            'razao_social': 'Padaria Trigo Dourado',
            'cnpj_normalizado': '34.670.656/2729-80',
            'telefone_normalizado': '(61) 91444-2375',
            'email': 'contato@padariatrigo.com.br',
            'bairro_normalizado': 'Taguatinga',
            'cep_normalizado': '72140-010',
            'data_cadastro_normalizado': '2022-07-21',
            'vendedor': self.vendedor.pk,
        }
        dados.update(campos)
        return dados

    def criar_cliente(self, **campos):
        # Cria um cliente direto no banco (sem passar pela API)
        dados = self.dados_cliente(**campos)
        dados['vendedor_id'] = dados.pop('vendedor')
        return Cliente.objects.create(**dados)

    def ids_da_resposta(self, resposta):
        # Conjunto dos id_cliente devolvidos (compara sem depender da ordem)
        return {cliente['id_cliente'] for cliente in resposta.data}


class TokenTests(BaseAPITestCase):
# Login por token em /api/auth/token/

    def test_obter_token_com_credenciais_validas(self):
        resposta = self.client.post(
            URL_TOKEN, {'username': 'tester', 'password': SENHA_TESTE}, format='json'
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data['token'], self.token.key)

    def test_rejeitar_credenciais_invalidas(self):
        resposta = self.client.post(
            URL_TOKEN, {'username': 'tester', 'password': 'senha-errada'}, format='json'
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertNotIn('token', resposta.data)


class VendedorTests(BaseAPITestCase):
# CRUD de vendedores e regras de acesso

    def test_listar_vendedores(self):
        # Consulta (GET) é liberada sem login
        resposta = self.client.get(URL_VENDEDORES)
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        nomes = {vendedor['nome_vendedor'] for vendedor in resposta.data}
        self.assertEqual(nomes, {'Bruno Almeida', 'Camila Torres'})

    def test_consultar_vendedor_especifico(self):
        resposta = self.client.get(f'{URL_VENDEDORES}{self.vendedor.pk}/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data['nome_vendedor'], 'Bruno Almeida')

    def test_cadastrar_vendedor_com_autenticacao(self):
        self.autenticar()
        resposta = self.client.post(
            URL_VENDEDORES, {'nome_vendedor': 'Diego Martins'}, format='json'
        )
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Vendedor.objects.filter(nome_vendedor='Diego Martins').exists())

    def test_rejeitar_cadastro_de_vendedor_sem_autenticacao(self):
        resposta = self.client.post(
            URL_VENDEDORES, {'nome_vendedor': 'Diego Martins'}, format='json'
        )
        self.assertEqual(resposta.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertFalse(Vendedor.objects.filter(nome_vendedor='Diego Martins').exists())

    def test_atualizar_vendedor(self):
        self.autenticar()
        resposta = self.client.put(
            f'{URL_VENDEDORES}{self.vendedor.pk}/',
            {'nome_vendedor': 'Bruno A. Almeida'},
            format='json',
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.vendedor.refresh_from_db()  # recarrega do banco para ver o valor novo
        self.assertEqual(self.vendedor.nome_vendedor, 'Bruno A. Almeida')

    def test_rejeitar_alteracao_e_exclusao_de_vendedor_sem_autenticacao(self):
        url = f'{URL_VENDEDORES}{self.vendedor.pk}/'
        resposta_put = self.client.put(url, {'nome_vendedor': 'Alterado'}, format='json')
        resposta_delete = self.client.delete(url)
        self.assertEqual(resposta_put.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(resposta_delete.status_code, status.HTTP_401_UNAUTHORIZED)
        self.vendedor.refresh_from_db()
        self.assertEqual(self.vendedor.nome_vendedor, 'Bruno Almeida')

    def test_excluir_vendedor_sem_clientes(self):
        self.autenticar()
        resposta = self.client.delete(f'{URL_VENDEDORES}{self.vendedor.pk}/')
        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Vendedor.objects.filter(pk=self.vendedor.pk).exists())

    def test_impedir_exclusao_de_vendedor_com_clientes(self):
        self.criar_cliente()  # este cliente pertence ao self.vendedor
        self.autenticar()
        resposta = self.client.delete(f'{URL_VENDEDORES}{self.vendedor.pk}/')
        # 409 = conflito: a API recusa e explica o motivo na chave "detail"
        self.assertEqual(resposta.status_code, status.HTTP_409_CONFLICT)
        self.assertIn('detail', resposta.data)
        self.assertTrue(Vendedor.objects.filter(pk=self.vendedor.pk).exists())


class ClienteTests(BaseAPITestCase):
# CRUD de clientes, formatos dos campos e regras de acesso

    def test_listar_clientes(self):
        self.criar_cliente(id_cliente='CLI0001')
        self.criar_cliente(id_cliente='CLI0002')
        resposta = self.client.get(URL_CLIENTES)
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0001', 'CLI0002'})

    def test_consultar_cliente_especifico(self):
        cliente = self.criar_cliente()
        resposta = self.client.get(f'{URL_CLIENTES}{cliente.pk}/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data['id_cliente'], 'CLI0100')
        self.assertEqual(resposta.data['razao_social'], 'Padaria Trigo Dourado')

    def test_cadastrar_cliente_com_dados_validos(self):
        self.autenticar()
        resposta = self.client.post(URL_CLIENTES, self.dados_cliente(), format='json')
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertTrue(Cliente.objects.filter(id_cliente='CLI0100').exists())

    def test_cadastrar_cliente_sem_campos_opcionais(self):
        # Bairro, CEP, telefone e e-mail são opcionais
        self.autenticar()
        dados = {
            'id_cliente': 'CLI0200',
            'razao_social': 'Mercadinho Sem Dados Completos',
            'cnpj_normalizado': '82.675.869/2617-96',
            'data_cadastro_normalizado': '2022-06-23',
            'vendedor': self.vendedor.pk,
        }
        resposta = self.client.post(URL_CLIENTES, dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)

    def test_rejeitar_cadastro_com_campos_obrigatorios_ausentes(self):
        self.autenticar()
        resposta = self.client.post(URL_CLIENTES, {}, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        obrigatorios = ['id_cliente', 'razao_social', 'cnpj_normalizado',
                        'data_cadastro_normalizado', 'vendedor']
        for campo in obrigatorios:
            self.assertIn(campo, resposta.data)  # a API aponta o campo que falta
        opcionais = ['telefone_normalizado', 'email', 'bairro_normalizado', 'cep_normalizado']
        for campo in opcionais:
            self.assertNotIn(campo, resposta.data)  # opcionais não geram erro

    def test_rejeitar_id_cliente_repetido(self):
        self.criar_cliente()
        self.autenticar()
        resposta = self.client.post(URL_CLIENTES, self.dados_cliente(), format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('id_cliente', resposta.data)

    # Formatos de CNPJ e CEP

    def test_aceitar_cnpj_e_cep_com_mascara_e_guardar_sem_alterar(self):
        # CNPJ com máscara tem 18 caracteres; CEP com hífen tem 9
        self.autenticar()
        dados = self.dados_cliente(
            cnpj_normalizado='84.959.310/3413-16', cep_normalizado='71926-750'
        )
        resposta = self.client.post(URL_CLIENTES, dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        cliente = Cliente.objects.get(id_cliente='CLI0100')
        self.assertEqual(cliente.cnpj_normalizado, '84.959.310/3413-16')
        self.assertEqual(cliente.cep_normalizado, '71926-750')

    def test_rejeitar_cnpj_com_mais_de_18_caracteres(self):
        self.autenticar()
        dados = self.dados_cliente(cnpj_normalizado='84.959.310/3413-166')  # 19 caracteres
        resposta = self.client.post(URL_CLIENTES, dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('cnpj_normalizado', resposta.data)

    def test_rejeitar_cep_com_mais_de_9_caracteres(self):
        self.autenticar()
        dados = self.dados_cliente(cep_normalizado='71926-7500')  # 10 caracteres
        resposta = self.client.post(URL_CLIENTES, dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('cep_normalizado', resposta.data)

    # Atualização e exclusão

    def test_atualizar_cliente_por_put(self):
        # PUT substitui o registro inteiro: precisa enviar todos os campos obrigatórios
        cliente = self.criar_cliente()
        self.autenticar()
        dados = self.dados_cliente(razao_social='Padaria Alterada')
        resposta = self.client.put(f'{URL_CLIENTES}{cliente.pk}/', dados, format='json')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        cliente.refresh_from_db()
        self.assertEqual(cliente.razao_social, 'Padaria Alterada')

    def test_atualizar_cliente_parcialmente_por_patch(self):
        # PATCH altera só os campos enviados; os outros continuam iguais
        cliente = self.criar_cliente()
        self.autenticar()
        resposta = self.client.patch(
            f'{URL_CLIENTES}{cliente.pk}/', {'bairro_normalizado': 'Águas Claras'},
            format='json',
        )
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        cliente.refresh_from_db()
        self.assertEqual(cliente.bairro_normalizado, 'Águas Claras')
        self.assertEqual(cliente.razao_social, 'Padaria Trigo Dourado')

    def test_excluir_cliente(self):
        cliente = self.criar_cliente()
        self.autenticar()
        resposta = self.client.delete(f'{URL_CLIENTES}{cliente.pk}/')
        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Cliente.objects.filter(pk=cliente.pk).exists())

    def test_impedir_alteracoes_sem_autenticacao(self):
        cliente = self.criar_cliente()
        url_detalhe = f'{URL_CLIENTES}{cliente.pk}/'
        tentativas = [
            self.client.post(
                URL_CLIENTES, self.dados_cliente(id_cliente='CLI0999'), format='json'
            ),
            self.client.put(
                url_detalhe, self.dados_cliente(razao_social='Alterado'), format='json'
            ),
            self.client.patch(url_detalhe, {'razao_social': 'Alterado'}, format='json'),
            self.client.delete(url_detalhe),
        ]
        for resposta in tentativas:
            self.assertEqual(resposta.status_code, status.HTTP_401_UNAUTHORIZED)
        # Confirma que nada mudou no banco
        cliente.refresh_from_db()
        self.assertEqual(cliente.razao_social, 'Padaria Trigo Dourado')
        self.assertFalse(Cliente.objects.filter(id_cliente='CLI0999').exists())


class FiltrosERotasTests(BaseAPITestCase):
#Filtros de /api/clientes/ e as rotas de consulta por bairro e vendedor

    def setUp(self):
        super().setUp()  # mantém os dados da classe base (usuário, token, vendedores)
        # Seis clientes. Os bairros imitam as variações que vêm da API pública de CEP
        self.criar_cliente(
            id_cliente='CLI0001', razao_social='Mercadinho Boa Vista',
            cnpj_normalizado='11.111.111/1111-11', bairro_normalizado='Sul (Águas Claras)',
            vendedor=self.vendedor.pk,
        )
        self.criar_cliente(
            id_cliente='CLI0002', razao_social='Comercial São Judas',
            cnpj_normalizado='22.222.222/2222-22', bairro_normalizado='Taguatinga',
            vendedor=self.vendedor2.pk,
        )
        self.criar_cliente(
            id_cliente='CLI0003', razao_social='Armarinhos Silva',
            cnpj_normalizado='33.333.333/3333-33', bairro_normalizado='Taguatinga - DF',
            vendedor=self.vendedor.pk,
        )
        self.criar_cliente(
            id_cliente='CLI0004', razao_social='Empório Vale Verde',
            cnpj_normalizado='44.444.444/4444-44', bairro_normalizado='Águas Claras',
            vendedor=self.vendedor2.pk,
        )
        self.criar_cliente(
            id_cliente='CLI0005', razao_social='Mercado Cantinho do Sabor',
            cnpj_normalizado='55.555.555/5555-55', bairro_normalizado='Aguas Claras - DF',
            vendedor=self.vendedor.pk,
        )
        self.criar_cliente(
            id_cliente='CLI0006', razao_social='Bazar Flor de Lis',
            cnpj_normalizado='66.666.666/6666-66', bairro_normalizado='Guará II',
            vendedor=self.vendedor2.pk,
        )

    # Filtros pela URL (?campo=valor): comparam o valor EXATO 

    def test_filtro_por_id_cliente(self):
        resposta = self.client.get(URL_CLIENTES, {'id_cliente': 'CLI0001'})
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0001'})

    def test_filtro_por_bairro_exato(self):
        # O filtro compara o texto inteiro: "Taguatinga" não inclui "Taguatinga - DF"
        resposta = self.client.get(URL_CLIENTES, {'bairro_normalizado': 'Taguatinga'})
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0002'})

    def test_filtro_por_vendedor(self):
        resposta = self.client.get(URL_CLIENTES, {'vendedor': self.vendedor.pk})
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0001', 'CLI0003', 'CLI0005'})

    def test_filtro_por_cnpj_com_mascara(self):
        resposta = self.client.get(URL_CLIENTES, {'cnpj_normalizado': '33.333.333/3333-33'})
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0003'})

    def test_filtros_combinados(self):
        resposta = self.client.get(
            URL_CLIENTES,
            {'bairro_normalizado': 'Taguatinga - DF', 'vendedor': self.vendedor.pk},
        )
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0003'})

    def test_filtro_sem_resultado_devolve_lista_vazia(self):
        # Só existe "Guará II"; o filtro exato por "Guará" não encontra nada
        resposta = self.client.get(URL_CLIENTES, {'bairro_normalizado': 'Guará'})
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 0)

    # Rota /api/clientes/bairro/{nome}/: busca por trecho, sem acentos (depende do PostgreSQL com a extensão unaccent)

    def test_rota_por_bairro_encontra_as_variacoes(self):
        resposta = self.client.get(f'{URL_CLIENTES}bairro/Taguatinga/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0002', 'CLI0003'})

    def test_rota_por_bairro_com_acento_e_espaco(self):
        # quote() converte o nome para o formato de URL (Águas%20Claras)
        resposta = self.client.get(f'{URL_CLIENTES}bairro/{quote("Águas Claras")}/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0001', 'CLI0004', 'CLI0005'})

    def test_rota_por_bairro_ignora_acentos_e_maiusculas(self):
        # Sem acento e em minúsculas: encontra tanto "Águas Claras" quanto "Aguas Claras - DF"
        resposta = self.client.get(f'{URL_CLIENTES}bairro/{quote("aguas claras")}/')
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0001', 'CLI0004', 'CLI0005'})

    def test_rota_por_bairro_em_maiusculas(self):
        resposta = self.client.get(f'{URL_CLIENTES}bairro/{quote("AGUAS CLARAS")}/')
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0001', 'CLI0004', 'CLI0005'})

    def test_rota_por_bairro_busca_por_trecho_do_nome(self):
        # "Sul" aparece só em "Sul (Águas Claras)"
        resposta = self.client.get(f'{URL_CLIENTES}bairro/Sul/')
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0001'})

    def test_rota_por_bairro_sem_acento_encontra_nome_com_acento(self):
        resposta = self.client.get(f'{URL_CLIENTES}bairro/guara/')
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0006'})

    def test_rota_por_bairro_inexistente_devolve_lista_vazia(self):
        resposta = self.client.get(f'{URL_CLIENTES}bairro/{quote("Bairro Que Nao Existe")}/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resposta.data), 0)

    # Rotas por vendedor

    def test_rota_clientes_por_vendedor(self):
        resposta = self.client.get(f'{URL_CLIENTES}vendedor/{self.vendedor.pk}/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0001', 'CLI0003', 'CLI0005'})

    def test_rota_clientes_por_vendedor_inexistente(self):
        resposta = self.client.get(f'{URL_CLIENTES}vendedor/999999/')
        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)

    def test_rota_clientes_do_vendedor(self):
        resposta = self.client.get(f'{URL_VENDEDORES}{self.vendedor2.pk}/clientes/')
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(self.ids_da_resposta(resposta), {'CLI0002', 'CLI0004', 'CLI0006'})

    def test_rota_clientes_do_vendedor_inexistente(self):
        resposta = self.client.get(f'{URL_VENDEDORES}999999/clientes/')
        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)
