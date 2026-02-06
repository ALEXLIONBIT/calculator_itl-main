# Import
from flask import Flask, render_template, request


app = Flask(__name__)

def result_calculate(size, lights, device):
    # Variabili che consentono di calcolare il consumo energetico degli apparecchi
    home_coef = 100
    light_coef = 0.04
    devices_coef = 5  
    print(size) 
    return size * home_coef + lights * light_coef + device * devices_coef

# La prima pagina
@app.route('/')
def index():
    return render_template('index.html')

# La seconda pagina
@app.route('/<size>')
def lights(size):
    return render_template(
                            'lights.html', 
                            size=size
                           )

# La terza pagina
@app.route('/<size>/<lights>')
def electronics(size, lights):
    return render_template(
                            'electronics.html',
                            size = size, 
                            lights = lights                           
                           )
name = request.form["name"]
emeil = request.form["email"]
indirizzo = request.form["address"]
data = request.form["date"]
with open('data.txt', 'a', encoding='utf-8') as f:
    f.write(f'nome:{name},email:{emeil},indirizzo:{indirizzo},data:{data}\n')
# Calcolo
@app.route('/<size>/<lights>/<device>')
def end(size, lights, device):
    return render_template('end.html', 
                            result=result_calculate(int(size),
                                                    int(lights), 
                                                    int(device)
                                                    )
                        )
app.run(debug=True)
