from apps.common.utils import role_required, RoleChoices
from apps.products.models import Brand
from django.db.models import Count
from django.urls import reverse_lazy
from django.utils.decorators import method_decorator
from django.views.generic import ListView, CreateView, UpdateView, DeleteView

@method_decorator(role_required([RoleChoices.Admin, RoleChoices.Vendedor]), name='dispatch')

class BrandListView(ListView):
    model = Brand
    template_name = 'brand/list.html'
    context_object_name = 'brands'

    def get_queryset(self):
        qs = Brand.objects \
            .annotate(count=Count('products')) \
            .order_by('-count')
        return qs

@method_decorator(role_required([RoleChoices.Admin, RoleChoices.Vendedor]), name='dispatch')

class BrandCreateView(CreateView):
    model = Brand
    template_name = 'brand/create.html'
    fields = '__all__'
    success_url = reverse_lazy('core:products:brand-list')

@method_decorator(role_required([RoleChoices.Admin, RoleChoices.Vendedor]), name='dispatch')

class BrandUpdateView(UpdateView):
    model = Brand
    fields = '__all__'
    success_url = reverse_lazy('core:products:brand-list')
    template_name = 'brand/create.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['is_updated'] = True
        return context
