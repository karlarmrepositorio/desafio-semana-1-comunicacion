import subprocess

# Función reutilizable para preparar entradas y verificar salidas
def prepare_and_assert(input_array, output_array):
    # Convertir inputs a string codificado
    input_string = '\n'.join(input_array)
    input_data = input_string.encode('utf-8')
    expected_output = '\n'.join(output_array)

    # Ejecutar el script y capturar salida
    result = subprocess.run(['python', 'main.py'], input=input_data, stdout=subprocess.PIPE)
    output_bytes = result.stdout.strip()
    output_string = output_bytes.decode('utf-8')

    # Verificar que la salida esperada esté incluida
    assert expected_output in output_string

# Test 1: verificar que la emoción esté al final del mensaje
def test_emocion_motivado():
    input_array = [
        'Ana',
        'Frontend Developer',
        'Recursividad',
        'confusa',
        'el pizarrón',
        'una taza',
        '¡Sigue así!'
    ]
    output_array = [
        'Ana forma parte de un equipo como Frontend Developer. Hoy decidió enfrentarse al temido tema: Recursividad. Al principio le pareció confusa, pero encontró una forma genial de explicarlo en el pizarrón. Usó un(a) una taza para hacerlo más entendible. Al final, todo el equipo aplaudió y dijo: ¡Sigue así!.'
    ]
    prepare_and_assert(input_array, output_array)

# Test 2: prueba de entrada repetitiva
def test_todo_igual():
    input_array = ['tomate'] * 7
    output_array = [
        'tomate forma parte de un equipo como tomate. Hoy decidió enfrentarse al temido tema: tomate. Al principio le pareció tomate, pero encontró una forma genial de explicarlo en tomate. Usó un(a) tomate para hacerlo más entendible. Al final, todo el equipo aplaudió y dijo: tomate.'
    ]
    prepare_and_assert(input_array, output_array)

# Test 3: verificar que el lugar y el objeto estén presentes
def test_lugar_y_objeto():
    input_array = [
        'Luis',
        'Ingeniero de Datos',
        'Big Data',
        'gigante',
        'una sala virtual',
        'una diapositiva animada',
        '¡Lo entendí!'
    ]
    output_array = [
        'en una sala virtual. Usó un(a) una diapositiva animada para hacerlo más entendible. Al final, todo el equipo aplaudió y dijo: ¡Lo entendí!.'
    ]
    prepare_and_assert(input_array, output_array)

# Test 4: expresión creativa
def test_expresion_larga():
    input_array = [
        'Carlos',
        'QA Tester',
        'Test de integración',
        'pesado',
        'la cafetería',
        'una servilleta',
        '¡Explícalo como si tuvieras hambre!'
    ]
    output_array = [
        'Carlos forma parte de un equipo como QA Tester. Hoy decidió enfrentarse al temido tema: Test de integración. Al principio le pareció pesado, pero encontró una forma genial de explicarlo en la cafetería. Usó un(a) una servilleta para hacerlo más entendible. Al final, todo el equipo aplaudió y dijo: ¡Explícalo como si tuvieras hambre!.'
    ]
    prepare_and_assert(input_array, output_array)

# Test 5: nombre y rol cambiados
def test_nombre_y_rol():
    input_array = [
        'Lucía',
        'Scrum Master',
        'Gestión Ágil',
        'interesante',
        'el mural',
        'una ficha de colores',
        '¡Buen trabajo!'
    ]
    output_array = [
        'Lucía forma parte de un equipo como Scrum Master.'
    ]
    prepare_and_assert(input_array, output_array)
