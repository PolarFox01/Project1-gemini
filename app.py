from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    user_info = {
        'name': 'Artem Fox',
        'age': 19,
        'location': 'Buenos Aires, Argentina',
        'education': 'Informatics Specialization (High School Senior)',
        'languages': [
            {'lang': 'Russian', 'level': 'Native'},
            {'lang': 'English', 'level': 'Professional'},
            {'lang': 'Spanish', 'level': 'Advanced'},
            {'lang': 'Serbian', 'level': 'Intermediate'}
        ],
        'tech_skills': ['Python', 'HTML/CSS', 'SQL Databases', 'GameDev Basics'],
        'field_experience': [
            {'title': 'Apartment Remodeling', 'desc': 'End-to-end renovation with a focus on material procurement and finishing.'},
            {'title': 'Crypto Asset Management', 'desc': 'Active monitoring and trading of USDT, USDC, and Bitcoin via Bybit.'},
            {'title': 'Aviation Systems Interest', 'desc': 'Deep study of 20th-century armored vehicles and military aviation engineering.'}
        ],
        'soft_skills': ['Tactical Analysis', 'Multilingual Communication', 'Disciplined Practice (Shooting Range)', 'Precision Cooking'],
        'objectives': [
            'Win upcoming Python Programming Competition',
            'Secure entry-level Software Development or Data role',
            'Master GameDev fundamentals'
        ],
        'links': [
            {'name': 'GitHub', 'url': 'https://github.com/PolarFox01', 'id': 'UPLINK-01'},
            {'name': 'Gmail', 'url': '#', 'id': 'UPLINK-02', 'email': 'artemhasashi@gmail.com'}
        ]
    }
    return render_template('index.html', user=user_info)

if __name__ == '__main__':
    app.run(debug=True)
