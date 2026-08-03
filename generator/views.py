from django.shortcuts import render
import random
import string

def password_generator(request):
    password = ''
    length = 12  # default value
    
    if request.method == 'POST':
        # Get values from form
        length = int(request.POST.get('length', 12))
        include_uppercase = request.POST.get('uppercase') == 'on'
        include_lowercase = request.POST.get('lowercase') == 'on'
        include_digits = request.POST.get('digits') == 'on'
        include_special = request.POST.get('special') == 'on'
        
        # Build character pool based on user selection
        character_pool = ''
        
        if include_lowercase:
            character_pool += string.ascii_lowercase
        if include_uppercase:
            character_pool += string.ascii_uppercase
        if include_digits:
            character_pool += string.digits
        if include_special:
            character_pool += string.punctuation
        
        # If no character type is selected, use all
        if not character_pool:
            character_pool = string.ascii_letters + string.digits + string.punctuation
        
        # Generate password
        password = ''.join(random.choice(character_pool) for _ in range(length))
    
    context = {
        'password': password,
        'length': length,
    }
    return render(request, 'generator/password_generator.html', context)