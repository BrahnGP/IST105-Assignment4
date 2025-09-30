from django.shortcuts import render
from .forms import InputForm
import math

def calculate_view(request):
    form = InputForm(request.POST or None)
    result = None
    error = None
    messages = []

    if request.method == 'POST':
        if form.is_valid():
            a = form.cleaned_data['a']
            b = form.cleaned_data['b']
            c = form.cleaned_data['c']

            # Validaciones
            if a < 1:
                messages.append("Value A is less than 1 (too small).")

            if b == 0:
                messages.append("Value B is zero and will not affect result.")

            if c < 0:
                error = "Value C is negative; operation canceled."
            else:
                c3 = c ** 3
                sqrt_c3 = math.sqrt(c3)
                if c3 > 1000:
                    partial = sqrt_c3 * 10
                else:
                    if a == 0:
                        error = "Division by zero: Value A is 0."
                    else:
                        partial = sqrt_c3 / a

                if error is None:
                    result = partial + b
        else:
            error = "Invalid input: please enter numeric values."

    context = {
        'form': form,
        'result': result,
        'error': error,
        'messages': messages
    }
    return render(request, 'calculator/result.html', context)

