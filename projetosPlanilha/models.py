from django.db import models
from datetime import date
import uuid


def checklist_padrao():
    return [
        {"nome": "Sem tarefa", "feito": True},
    ]
    
def checklist_pco():
    return [
        {"nome": "Ler documentação", "feito": False},
        {"nome": "Criar documento a partir de um projeto referencia", "feito": False},
        {"nome": "Atualizar dados na capa (acionamento, datas, projetista, analista)", "feito": False},
        {"nome": "Adicionar carimbo de aprovaçao", "feito": False},
        {"nome": "Adicionar lógica", "feito": False},
        {"nome": "Adicionar componentes no ly conforme", "feito": False},
        {"nome": "Gerar RB", "feito": False},
        {"nome": "Gerar RM GRAFICA", "feito": False},
        {"nome": "Atualizar controle de revisoes", "feito": False},
        {"nome": "Verificar paginas na capa", "feito": False},
        {"nome": "Colocar documento em EV", "feito": False},
        {"nome": "Criar PCR e anexar pco", "feito": False}
    ]
    
def checklist_lom():
    return [
        {"nome": "Verificar cor", "feito": False},
        {"nome": "Verificar exportação da pintura", "feito": False},
        {"nome": "Conferir componentes no ly", "feito": False},
        {"nome": "Verificar cotas e medidas", "feito": False},
        {"nome": "Gerar PDF a capa, ly e rm", "feito": False},
        {"nome": "Exporta PDF para o sap e deixar em EV", "feito": False},
        {"nome": "Enviar PCR", "feito": False}
    ]
    
def checklist_l120():
    return [
        {"nome": "Gerar ECM", "feito": False},
        {"nome": "Sincronizar LT", "feito": False},
        {"nome": "Verificar o itens listados", "feito": False},
        {"nome": "Verificar itens criticos", "feito": False},
        {"nome": "Enviar PCR", "feito": False}
    ]
    
    
def checklist_l90():
    return [
        {"nome": "Verificar compra de itens criticos", "feito": False},
        {"nome": "Se necessario gerar ECM e sincronizar LT", "feito": False},
        {"nome": "Enviar PCR", "feito": False}
    ]
    
    
def checklist_l60():
    return [
        {"nome": "Verificar compra de disjuntores, contatores", "feito": False},
        {"nome": "Se necessario gerar ECM e sincronizar LT", "feito": False},
        {"nome": "Enviar PCR", "feito": False}
    ]
    
def checklist_l45():
    return [
        {"nome": "Verificar compra de cabos de interligaçao entre colunas", "feito": False},
        {"nome": "Se necessario gerar ECM e sincronizar LT", "feito": False},
        {"nome": "Enviar PCR", "feito": False}
    ]
    
def checklist_l30():
    return [
        {"nome": "Verificar compra de componentes em geral", "feito": False},
        {"nome": "Se necessario gerar ECM e sincronizar LT", "feito": False},
        {"nome": "Enviar PCR", "feito": False}
    ]
    
    
    
def checklist_prf():
    return [
        {"nome": "Ler documentação", "feito": False},
        {"nome": "Verificar se não há comentários em claim mecânica (se tiver alguma feita)", "feito": False},
        {"nome": "Verificar se não há outros comentários além da aprovação", "feito": False},
        {"nome": "Verificar lógica eletrica/mecanica", "feito": False},
        {"nome": "Verificar bitolas", "feito": False},
        {"nome": "Conferir conexões com MC", "feito": False},
        {"nome": "Atribuir tag com ATTAG", "feito": False},
        {"nome": "Verificar colunas com comando PN", "feito": False},
        {"nome": "Atribuir comp. ly com CLE e CL", "feito": False},
        {"nome": "Gerar tf com comando FF e TF", "feito": False},
        {"nome": "comprar cabos", "feito": False}, 
        {"nome": "Verificar sequencia e bitola das RB ", "feito": False},
        {"nome": "Gerar régua de bornes", "feito": False},
        {"nome": "Gerar RM GRAFICA", "feito": False},
        {"nome": "Conferir diagrama unifilar", "feito": False},
        {"nome": "Atualizar controle de revisoes", "feito": False},
        {"nome": "Verificar paginas na capa", "feito": False},
        {"nome": "Criar ecm", "feito": False},
        {"nome": "Sincronizar Lista Técnica", "feito": False},
        {"nome": "Conferir lista técnica / Verificar itens avulso", "feito": False},
        {"nome": "Exportar plaquetas EXPLM", "feito": False},
        {"nome": "Colocar documentos em EV", "feito": False},
        {"nome": "Enviar PCR", "feito": False},
        {"nome": "CAT2 - (Não ultrapassar as horas diárias e total disponível)", "feito": False},
        {"nome": "Verificar se não tem materiais com pendências (Comando: WORKFLOW)", "feito": False}
    ]

class Projetos(models.Model):
    cliente = models.CharField('cliente', max_length=30, blank=True)
    pep = models.CharField('PEP', max_length=30, blank=True)
    material = models.CharField('Material', max_length=30, blank=True)
    halb = models.CharField('halb', max_length=30, blank=True)
    documento = models.CharField('documento', max_length=30, blank=True)
    cjmecanico = models.CharField('cjmecanico', max_length=30, blank=True)
    embalagem = models.CharField('embalagem', max_length=30, blank=True)
    kirk = models.CharField('kirk', max_length=30, blank=True)
    ov = models.CharField('ov', max_length=30, blank=True)
    claim = models.CharField('claim', max_length=30, blank=True)
    modelo = models.CharField('Modelo', max_length=50, blank=True)
    projetista = models.CharField('projetista', max_length=30, blank=True)
    pepista = models.CharField('pepista', max_length=30, blank=True)
    obs = models.TextField(blank=True)



    # CHECKS
    pco = models.BooleanField(default=True)
    pco_status = models.TextField(blank=True)
    pco_comentario = models.TextField(blank=True)
    pco_data = models.DateField(null=True, blank=True)

    l120 = models.BooleanField(default=True)
    l120_status = models.TextField(blank=True)
    l120_comentario = models.TextField(blank=True)
    l120_data = models.DateField(null=True, blank=True)

    l90 = models.BooleanField(default=True)
    l90_status = models.TextField(blank=True)
    l90_comentario = models.TextField(blank=True)
    l90_data = models.DateField(null=True, blank=True)

    apt = models.BooleanField(default=True)
    apt_status = models.TextField(blank=True)
    apt_comentario = models.TextField(blank=True)
    apt_data = models.DateField(null=True, blank=True)

    lom = models.BooleanField(default=True)
    lom_status = models.TextField(blank=True)
    lom_comentario = models.TextField(blank=True)
    lom_data = models.DateField(null=True, blank=True)

    l60 = models.BooleanField(default=True)
    l60_status = models.TextField(blank=True)
    l60_comentario = models.TextField(blank=True)
    l60_data = models.DateField(null=True, blank=True)

    l45 = models.BooleanField(default=True)
    l45_status = models.TextField(blank=True)
    l45_comentario = models.TextField(blank=True)
    l45_data = models.DateField(null=True, blank=True)

    l30 = models.BooleanField(default=True)
    l30_status = models.TextField(blank=True)
    l30_comentario = models.TextField(blank=True)
    l30_data = models.DateField(null=True, blank=True)

    prf = models.BooleanField(default=True)
    prf_status = models.TextField(blank=True)
    prf_comentario = models.TextField(blank=True)
    prf_data = models.DateField(null=True, blank=True)

    pce = models.BooleanField(default=True)
    pce_status = models.TextField(blank=True)
    pce_comentario = models.TextField(blank=True)
    pce_data = models.DateField(null=True, blank=True)

    afa = models.BooleanField(default=True)
    afa_status = models.TextField(blank=True)
    afa_comentario = models.TextField(blank=True)
    afa_data = models.DateField(null=True, blank=True)
    
    data_sap = models.DateField(null=True, blank=True)

    
    criado_em = models.DateTimeField(auto_now_add=True)
    
    
    pco_checklist = models.JSONField(default=checklist_pco, blank=True)
    l120_checklist = models.JSONField(default=checklist_l120, blank=True)
    l90_checklist = models.JSONField(default=checklist_l90, blank=True)
    apt_checklist = models.JSONField(default=checklist_padrao, blank=True)
    lom_checklist = models.JSONField(default=checklist_lom, blank=True)
    l60_checklist = models.JSONField(default=checklist_l60, blank=True)
    l45_checklist = models.JSONField(default=checklist_l45, blank=True)
    l30_checklist = models.JSONField(default=checklist_l30, blank=True)
    prf_checklist = models.JSONField(default=checklist_prf, blank=True)
    pce_checklist = models.JSONField(default=checklist_padrao, blank=True)
    afa_checklist = models.JSONField(default=checklist_padrao, blank=True)

    def __str__(self):
        return self.pep
        
    # 🔥 PROGRESSO BASEADO NA ETAPA MAIS AVANÇADA
    def progresso(self):
        soma = 0
        if self.prf:
            soma += 25
        if self.l30:
            soma += 5
        if self.l45:
            soma += 10
        if self.l60:
            soma += 5
        if self.lom:
            soma += 10
        if self.l90:
            soma += 5
        if self.l120:
            soma += 10
        if self.pco:
            soma += 25
        if self.afa:
            soma += 2
        if self.pce:
            soma += 3
        return soma
     

    def proxima_tarefa(self):
        hoje = date.today()

        etapas = [
            ("PCO", self.pco, self.pco_data),
            ("L120", self.l120, self.l120_data),
            ("L90", self.l90, self.l90_data),
            ("APT", self.apt, self.apt_data),
            ("LOM", self.lom, self.lom_data),
            ("L60", self.l60, self.l60_data),
            ("L45", self.l45, self.l45_data),
            ("L30", self.l30, self.l30_data),
            ("PRF", self.prf, self.prf_data),
            ("PCE", self.pce, self.pce_data),
            ("AFA", self.afa, self.afa_data),
        ]

        tarefas_pendentes = []

        for nome, feito, data in etapas:
            # Se NÃO estiver concluída
            if not feito:
                if data:
                    diferenca = (data - hoje).days
                else:
                    diferenca = None

                tarefas_pendentes.append({
                    "nome": nome,
                    "data": data,
                    "dias": diferenca
                })

        # 🔥 Se NÃO existir nenhuma pendente
        if not tarefas_pendentes:
            return {
                "nome": "Concluido",
                "data": self.afa_data,
                "dias": 0
            }

        # Ordena pela data mais próxima
        tarefas_pendentes.sort(key=lambda x: x["data"] or hoje)

        return tarefas_pendentes[0]

def upload_projeto_path(instance, filename):
    if instance.projeto and instance.projeto.id:
        projeto_id = instance.projeto.id
    else:
        projeto_id = "temp"

    ext = filename.split('.')[-1]
    nome = f"{uuid.uuid4()}.{ext}"

    return f'projetos/{projeto_id}/{nome}'


class Arquivo(models.Model):
    projeto = models.ForeignKey(Projetos, on_delete=models.CASCADE, related_name='arquivos')
    arquivo = models.FileField(upload_to=upload_projeto_path)

    nome_original = models.CharField(max_length=255, blank=True)  # 👈 NOVO

    criado_em = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.arquivo and not self.nome_original:
            # pega o nome que o usuário enviou
            self.nome_original = self.arquivo.name.split('/')[-1]
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Arquivo do projeto {self.projeto.pep}"
        
class DadosTecnicos(models.Model):
    projeto = models.ForeignKey(Projetos, on_delete=models.CASCADE, related_name='dados_tecnicos')
    regiao = models.CharField(max_length=50, blank=True)
    produto = models.CharField(max_length=50, blank=True)
    correntenominal = models.CharField(max_length=50, blank=True)
    uout = models.CharField(max_length=50, blank=True)
    materialtrafo = models.CharField(max_length=50, blank=True)
    uin = models.CharField(max_length=20, blank=True)
    idioma = models.CharField(max_length=20, blank=True)
    refrigeracao = models.CharField(max_length=50, blank=True)
    protecaoentrada = models.CharField(max_length=20, blank=True)
    tipocapacitor = models.CharField(max_length=20, blank=True)
    tipocelula = models.CharField(max_length=20, blank=True)
    retificador = models.CharField(max_length=50, blank=True)
    filtrosaida = models.CharField(max_length=50, blank=True)
    funcaoplc = models.CharField(max_length=50, blank=True)
    fontecomando = models.CharField(max_length=50, blank=True)
    ups = models.CharField(max_length=50, blank=True)
    redecomunicacao = models.CharField(max_length=50, blank=True)
    ihm = models.CharField(max_length=50, blank=True)
    transferencia = models.CharField(max_length=50, blank=True)
    mestre_escravo = models.CharField(max_length=50, blank=True)
    certificacao = models.CharField(max_length=50, blank=True)
    mecanica_especial = models.CharField(max_length=50, blank=True)
    entrada_cabos = models.CharField(max_length=50, blank=True)
    grau_protecao = models.CharField(max_length=20, blank=True)
    abalo_sismico = models.CharField(max_length=20, blank=True)
    plano_pintura = models.CharField(max_length=50, blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.produto} ({self.projeto.pep})"