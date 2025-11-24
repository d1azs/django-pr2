from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
from datetime import datetime
import zlib
import base64

def calculate_age(year):
    try:
        birth_year = int(year)
    except (ValueError, TypeError):
        return None
    current_year = datetime.now().year
    return current_year - birth_year


def hello_path(request, name, year):
    age = calculate_age(year)
    if age is None or age < 0:
        return HttpResponse("Невірний рік народження", status=400)

    text = f"Hello {name}! Тобі {age} років."
    return HttpResponse(text)


def hello_get(request):
    name = request.GET.get('name', 'Гість')
    year = request.GET.get('year')

    if year is None:
        text = f"Hello {name}! Не вказано рік народження."
        return HttpResponse(text)

    age = calculate_age(year)
    if age is None or age < 0:
        return HttpResponse("Невірний рік народження", status=400)

    text = f"Hello {name}! Тобі {age} років."
    return HttpResponse(text)


@csrf_exempt
def hello_post(request):
    if request.method != 'POST':
        return HttpResponse("Використовуйте POST-запит", status=405)

    name = request.POST.get('name', 'Гість')
    year = request.POST.get('year')

    if year is None:
        text = f"Hello {name}! Не вказано рік народження у POST-запиті."
        return HttpResponse(text)

    age = calculate_age(year)
    if age is None or age < 0:
        return HttpResponse("Невірний рік народження у POST-запиті.", status=400)

    text = f"Hello {name}! Тобі {age} років (дані з POST)."
    return HttpResponse(text)


@csrf_exempt
def compress_view(request):
    if request.method != 'POST':
        return HttpResponse("Використовуйте POST-запит", status=405)

    text = request.POST.get('text')
    if not text:
        return HttpResponse("Не передано параметр 'text'", status=400)

    original_bytes = text.encode('utf-8')

    compressed_bytes = zlib.compress(original_bytes)

    compressed_b64 = base64.b64encode(compressed_bytes).decode('utf-8')

    return JsonResponse({
        'original_text': text,
        'compressed_base64': compressed_b64,
        'original_size': len(original_bytes),
        'compressed_size': len(compressed_bytes),
    })


@csrf_exempt
def decompress_view(request):
    if request.method != 'POST':
        return HttpResponse("Використовуйте POST-запит", status=405)

    data = request.POST.get('data')
    if not data:
        return HttpResponse("Не передано параметр 'data'", status=400)

    try:
        compressed_bytes = base64.b64decode(data.encode('utf-8'))
        original_bytes = zlib.decompress(compressed_bytes)
        original_text = original_bytes.decode('utf-8')
    except Exception as e:
        return HttpResponse(f"Помилка при декомпресії: {e}", status=400)

    return JsonResponse({
        'decompressed_text': original_text
    })