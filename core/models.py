import uuid
from django.db import models
from stdimage.models import StdImageField

def get_file_path(_instance, filename):
    exit = filename.split('.')[-1]
    filename = f'{uuid.uuid4()}.{exit}'
    return filename
# Create your models here.
class Base(models.Model):
    criados = models.DateField('criacao', auto_now_add=True)
    modificado = models.DateField('atualizacao', auto_now=True)
    ativo = models.BooleanField('ativo', default=True)
    
    class Meta:
        abstract = True

class Servico(Base):
    ICONE_CHOICES = (
        ('lni-cog', 'Engrenagem'),
        ('lni-stats-up', 'Grafico'),
        ('lni-users', 'Usuarios'),
        ('lni-layers', 'Design'),
        ('lni-mobile', 'Mobile'),
        ('lni-rocket', 'Foguete'),
    )
    Servico = models.CharField('servico', max_length=100)
    descricao = models.TextField('descricao', max_length=200)
    icone = models.CharField('icone', max_length=13, choices=ICONE_CHOICES)
    class Meta:
        verbose_name =  'Serviço'
        verbose_name_plural = 'Serviços'
    def __str__(self):
        return self.Servico
class Feature(Base):
  ICONES_CHOICES =(
      ('lni-rocket', 'Foguete'),
      ('lni-laptop-phone', 'Laptop'),
      ('lni-cog', 'Engrenagem'),
      ('lni-leaf', 'Folha'),
      ('lni-layers', 'Design'),
      ('lni-mobile', 'Mobile'),


  )
  
  titulo = models.CharField('Titulo', max_length=100)
  descricao = models.TextField('Descrição', max_length=100)
  icone = models.CharField('Icone', max_length=20, choices = ICONES_CHOICES)
  
  class Meta:
        verbose_name = 'Feature'
        verbose_name_plural = 'Features'
  def __str__(self):
        return self.titulo
  

class Cargo(Base):
    cargo = models.CharField('Cargo', max_length=100)

    class Meta:
        verbose_name = 'Cargo'
        verbose_name_plural = 'Cargos'
    def __str__(self):
        return self.cargo
class Funcionario (Base):
    nome = models.CharField('Nome', max_length=100)
    Cargo = models.ForeignKey('Cargo', verbose_name='Cargo', on_delete=models.CASCADE)
    bio = models.TextField('Bio', max_length=200)
    imagem = StdImageField('Imagem', upload_to=get_file_path, variations={'thumb': {'width': 480, 'height': 480, 'crop': True}})
    facebook = models.CharField('Facebook',  max_length=100, default='#')
    twitter = models.CharField('Twitter',  max_length=100, default='#')
    instagram = models.CharField('Instagram',  max_length=100, default='#')
    class Meta:
        verbose_name = 'Funcionário'
        verbose_name_plural = 'Funcionários'
    
    def __str__(self):
        return self.nome


