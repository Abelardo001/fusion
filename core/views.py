from django.views.generic import FormView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Servico, Funcionario, Feature
from .forms import ContactoForm

class IndexView(FormView):
    template_name = 'index.html'
    form_class = ContactoForm
    success_url  = reverse_lazy('index')
    def get_context_data(self, **kwargs):
        context = super(IndexView, self).get_context_data(**kwargs)
        context['servicos'] = Servico.objects.order_by('?').all()
        context['funcionario'] = Funcionario.objects.order_by('?').all()
        context['feature'] = Feature.objects.order_by('?').all()
        return context
    def form_valid(self, form):
        form.send_mail()
        messages.success(self.request, 'Email Enviando com sucesso')
        return super(IndexView, self).form_valid(form)
    def form_invalid(self, form, *args, **kwargs):
        messages.error(self.request, 'Erro ao enviar o email')
        return super(IndexView, self).form_invalid(form, *args, **kwargs)

 

