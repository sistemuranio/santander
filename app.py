#archivo principal de la aplicación
from flask import Flask, request, redirect, render_template
app = Flask(__name__)

import json
def guardar_datos():
    with open('tareas.json', 'w') as f:
        json.dump({'siguiente_id': siguiente_id, 'tareas':tareas}, f)

#estructura de datos
tareas = []
siguiente_id = 1

#funciones para agrega y marcar
def agregar_tarea(texto):
    global siguiente_id
    tareas.append({'id':siguiente_id, 'texto':texto, 'completada':False})
    siguiente_id += 1
    guardar_datos

def completar_tarea(id):
    for tarea in tareas:
        if tarea['id'] == id:
            tarea['completada'] = True
            guardar_datos
            break

def cargar_datos():
    global siguiente_id, tareas
    try:
        with open('tareas.json', 'r') as f:
            data = json.load(f)
            tareas = data['tareas']
            siguiente_id = data['siguiente_id']
    except FileNotFoundError:
        pass

#ruta de agregar
@app.route('/agregar', methods=['POST'])
def agregar():
    texto_tarea = request.form.get('texto_tarea')
    if texto_tarea:
        agregar_tarea(texto_tarea)
    return redirect('/')

#ruta de completar
@app.route('/completar/<int:id>')
def completar(id):
    completar_tarea(id)
    return redirect('/')

#ordenar tareas:incompletas luego completadas
@app.route('/')
def index():
    tareas_ordenadas = sorted(tareas, key=lambda t: t['completada'])
    return render_template('index.html', tareas=tareas_ordenadas)

if __name__ == '__main__':
    app.run(debug=True, port=8000)