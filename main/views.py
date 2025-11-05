from django.shortcuts import render

def calculator_view(request):
    result = None
    expression = ""

    if request.method == "POST":
        expression = request.POST.get("expression", "")
        try:
            result = eval(expression)  # ⚠️ demo use only; don’t use eval in production
        except Exception:
            result = "Error"

    return render(request, "main/calculator.html", {
        "result": result,
        "expression": expression
    })
