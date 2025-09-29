
import os
from django.template.loader import render_to_string
from django.conf import settings
from django.http import HttpResponse, JsonResponse, HttpResponseBadRequest
from django.views.decorators.csrf import csrf_exempt
from .models import Invoice
from django.core.mail import EmailMessage

# WeasyPrint used earlier in requirements; use it to render HTML to PDF if available.
def generate_invoice_pdf(invoice_id):
    try:
        from weasyprint import HTML
    except Exception as e:
        raise RuntimeError('WeasyPrint is required for PDF generation: ' + str(e))
    inv = Invoice.objects.get(pk=invoice_id)
    html = render_to_string('invoice_template.html', {'invoice': inv})
    out_path = os.path.join(settings.BASE_DIR if hasattr(settings,'BASE_DIR') else '.', 'invoices')
    os.makedirs(out_path, exist_ok=True)
    file_path = os.path.join(out_path, f'invoice_{invoice_id}.pdf')
    HTML(string=html).write_pdf(file_path)
    inv.pdf_path = file_path
    inv.save()
    return file_path

@csrf_exempt
def invoice_generate_and_email(request, invoice_id):
    try:
        file_path = generate_invoice_pdf(invoice_id)
        inv = Invoice.objects.get(pk=invoice_id)
        # send email (console backend or configured SMTP)
        subject = f'Invoice #{invoice_id}'
        body = f'Attached is your invoice #{invoice_id}.'
        email = EmailMessage(subject, body, to=[inv.user.email])
        email.attach_file(file_path)
        email.send(fail_silently=False)
        return JsonResponse({'sent': True, 'file': file_path})
    except Exception as e:
        return HttpResponseBadRequest(str(e))
