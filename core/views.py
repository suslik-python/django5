from django.shortcuts import render

def main_page(request):
    return render(request, 'index.html', {})

def catalog_page(request):
    return render(request, 'catalog.html', {})

def contacts_page(request):
    return render(request, 'contacts.html', {})

def collections_page(request):
    return render(request, 'collections.html', {})