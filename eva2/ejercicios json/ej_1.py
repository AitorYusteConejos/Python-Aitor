import json

persona = { 
    'nombre': 'Ana',
    'edad' : 22,
    'activo': True,
    'cursos': ["Python", "JavaScript"]
}

json_indent = json.dumps(persona, indent=10)
print(json_indent)