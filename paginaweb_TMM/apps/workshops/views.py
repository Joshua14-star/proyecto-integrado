from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.utils import timezone
from .models import Workshop, Enrollment
from .forms import EnrollmentForm

# Vista principal: lista de talleres
def index(request):
    now = timezone.now()
    workshops = Workshop.objects.filter(published=True, date__gte=now).order_by('date')
    return render(request, 'workshops/index.html', {'workshops': workshops})

# Vista de detalle de un taller
def detail(request, slug):
    workshop = get_object_or_404(Workshop, slug=slug, published=True)
    form = EnrollmentForm()
    return render(request, 'workshops/detail.html', {'workshop': workshop, 'form': form})

# Vista de inscripción a un taller
def enroll(request, pk):
    workshop = get_object_or_404(Workshop, pk=pk, published=True)

    # verificar cupos
    if workshop.seats_left <= 0:
        messages.error(request, 'Lo sentimos, el taller está completo.')
        return redirect(workshop.get_absolute_url())

    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            enrollment = form.save(commit=False)
            enrollment.workshop = workshop
            enrollment.status = Enrollment.STATUS_PENDING
            enrollment.save()
            messages.success(request, 'Inscripción registrada correctamente. Pronto recibirás información para completar el pago.')
            return redirect('workshops:success')
    else:
        form = EnrollmentForm()

    return render(request, 'workshops/enroll.html', {'workshop': workshop, 'form': form})

# Vista de éxito después de inscripción
def success(request):
    return render(request, 'workshops/success.html')
