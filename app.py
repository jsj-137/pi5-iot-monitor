from flask import Flask, render_template
import requests

app = Flask(__name__)

def get_weather():
    try:
        response = requests.get('https://wttr.in/Lima,Peru?format=j1', timeout=5)
        data = response.json()
        current = data['current_condition'][0]
        return {
            'temp': current['temp_C'],
            'feels_like': current['FeelsLikeC'],
            'description': current['weatherDesc'][0]['value'],
            'humidity': current['humidity']
        }
    except:
        return {
            'temp': '--',
            'feels_like': '--',
            'description': 'No disponible',
            'humidity': '--'
        }

def get_location():
    try:
        response = requests.get('http://ip-api.com/json/', timeout=5)
        data = response.json()
        return {'country': data['country'],
            'lat': data['lat'],
            'lon': data['lon']
        }
    except:
        return {
            'city': 'Surquillo',
            'region': 'Lima',
            'country': 'Perú',
            'lat': '-12.11',
            'lon': '-77.02'
        }

@app.route('/')
def home():
    weather = get_weather()
    location = get_location()
    return render_template('index.html', weather=weather, location=location)

@app.route('/status')
def status():
    return {'status': 'ok', 'server': 'pi5-servidor'}
@app.route('/about')
def about():
    return render_template('about.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
