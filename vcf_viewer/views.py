from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator

from .models import FilteredAmostras, FilteredVariantes
from django.contrib.auth.decorators import login_required
from .filters import VarianteFilter, AmostraFilter

from django.shortcuts import get_object_or_404

from django.conf import settings
from django.http import FileResponse, HttpResponse, StreamingHttpResponse
from django.core.exceptions import PermissionDenied

# @login_required
def variantes(request):
    queryset = FilteredVariantes.objects.all()

    f = VarianteFilter(request.GET, queryset=queryset)
    
    paginator = Paginator(f.qs, 85) 
    
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    # Cria uma cópia da URL atual (request.GET)
    query_params = request.GET.copy()
    
    # Remove a páginação da cópia, se ela existir, para não duplicar
    if 'page' in query_params:
        del query_params['page']

    context = {
        "filter": f,
        "vcf_data": page_obj,
        # O urlencode transforma o dicionário em texto de URL (ex: "chrom=chr1&qual=50")
        "query_params": query_params.urlencode(), 
    }

    return render(request, "vcf_viewer/variantes.html", context)

# @login_required
def amostras(request):
    queryset = FilteredAmostras.objects.filter(nivel_sigilo=1)
    
    if request.user.is_staff:
        queryset = FilteredAmostras.objects.all()

    f = AmostraFilter(request.GET, queryset=queryset)
    
    paginator = Paginator(f.qs, 85) 
    
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    query_params = request.GET.copy()

    if 'page' in query_params:
        del query_params['page']

    context = {
        "filter": f,
        "vcf_data": page_obj,
        "query_params" : query_params.urlencode()
    }
        
    return render(request, 'vcf_viewer/amostras.html', context)

# @login_required
def variante_detalhes(request, id_variante):
    variante = get_object_or_404(FilteredVariantes, pk=id_variante)
    amostras = FilteredAmostras.objects.filter(id_variante=id_variante, nivel_sigilo=1)
    
    if request.user.is_staff:
        amostras = FilteredAmostras.objects.filter(id_variante=id_variante)

    f = AmostraFilter(request.GET, queryset=amostras)

    paginator = Paginator(f.qs, 85) 

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    query_params = request.GET.copy()
    
    if 'page' in query_params:
        del query_params['page']
    
    context = {
        "variante": variante,
        "filter": f,
        "amostras": page_obj,
        "query_params": query_params.urlencode()
    }

    return render(request, 'vcf_viewer/variante_detalhes.html', context)

# @login_required
def home(request):
    return render(request, 'home.html')

# @login_required
def download_vcf_filtrado(request):
    return StreamingHttpResponse(
        (f"{v.chrom}\t{v.pos}\t{v.id_variante}\t{v.ref}\t{v.alt}\t{v.qual}\t{v.filter}\tDP={v.info_dp};GT={v.info_gt}\n" for v in meu_filtro.qs),
        content_type="text/vcf",
        headers={'Content-Disposition': 'attachment; filename="resultado_filtrado.vcf"'}
)

# @login_required
def download_vcf_original(request, nome_arquivo):
    # permissões definidas no painel admin
    if not request.user.has_perm('vcf_viewer.download_permitido_staff'):
        raise PermissionDenied("Acesso negado a dados genômicos protegidos.")

    if settings.DEBUG:
        return FileResponse(open(f'/seu/caminho/local/{nome_arquivo}', 'rb'), as_attachment=True)

    # finalizar função

