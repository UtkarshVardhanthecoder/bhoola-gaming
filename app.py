# -*- coding: utf-8 -*-
from flask import Flask, render_template, request, redirect, url_for
import random

app = Flask(__name__)

GAMES = [
    {'id': 1, 'name': 'DICE', 'provider': 'Bhoola Originals', 'image': '🎲', 'category': 'originals', 'rtp': '95%', 'defaultBet': 10, 'target': 50},
    {'id': 2, 'name': 'PLINKO', 'provider': 'Bhoola Originals', 'image': '🎯', 'category': 'originals', 'rtp': '97%', 'defaultBet': 10},
    {'id': 3, 'name': 'MINES', 'provider': 'Bhoola Originals', 'image': '💣', 'category': 'originals', 'rtp': '97%', 'defaultBet': 10},
    {'id': 4, 'name': 'LIMBO', 'provider': 'Bhoola Originals', 'image': '🎈', 'category': 'originals', 'rtp': '99%', 'defaultBet': 10},
    {'id': 5, 'name': 'AVIATOR', 'provider': 'Spribe', 'image': '✈️', 'category': 'crash', 'rtp': '97%', 'defaultBet': 10},
    {'id': 6, 'name': 'JETX', 'provider': 'SmartSoft', 'image': '🚀', 'category': 'crash', 'rtp': '97%', 'defaultBet': 10},
    {'id': 7, 'name': 'HILO', 'provider': 'Bhoola Originals', 'image': '🃏', 'category': 'originals', 'rtp': '96%', 'defaultBet': 10},
    {'id': 8, 'name': 'ROULETTE', 'provider': 'Bhoola Originals', 'image': '🎡', 'category': 'table', 'rtp': '97%', 'defaultBet': 10},
    {'id': 9, 'name': 'BLACKJACK', 'provider': 'Bhoola Originals', 'image': '🃋', 'category': 'table', 'rtp': '99%', 'defaultBet': 25},
    {'id': 10, 'name': 'STAKES', 'provider': 'Bhoola Originals', 'image': '💎', 'category': 'slots', 'rtp': '94%', 'defaultBet': 10},
    {'id': 11, 'name': 'SWEET BONANZA', 'provider': 'Pragmatic', 'image': '🍬', 'category': 'slots', 'rtp': '96%', 'defaultBet': 10},
    {'id': 12, 'name': 'GATES OF OLYMPUS', 'provider': 'Pragmatic', 'image': '⚡', 'category': 'slots', 'rtp': '96%', 'defaultBet': 10},
    {'id': 13, 'name': 'CRASH', 'provider': 'Bhoola Originals', 'image': '💥', 'category': 'crash', 'rtp': '97%', 'defaultBet': 10},
    {'id': 14, 'name': 'DRAGON TIGER', 'provider': 'Pragmatic', 'image': '🐉', 'category': 'table', 'rtp': '97%', 'defaultBet': 10},
    {'id': 15, 'name': 'MONGO GOLD', 'provider': 'Pragmatic', 'image': '🦁', 'category': 'slots', 'rtp': '96%', 'defaultBet': 10},
    {'id': 16, 'name': 'KENO', 'provider': 'Bhoola Originals', 'image': '🎱', 'category': 'originals', 'rtp': '97%', 'defaultBet': 10},
]

@app.route('/')
def home():
    return render_template('index.html', games=GAMES[:8], all_games=GAMES)

@app.route('/games')
def games():
    category = request.args.get('category')
    if category:
        filtered = [g for g in GAMES if g['category'] == category]
    else:
        filtered = GAMES
    return render_template('games.html', games=filtered)

@app.route('/game/<int:game_id>')
def game(game_id):
    game = next((g for g in GAMES if g['id'] == game_id), None)
    if game:
        if game['name'] == 'PLINKO':
            return render_template('plinko.html', game=game)
        elif game['name'] == 'DICE':
            return render_template('dice.html', game=game)
        elif game['name'] == 'MINES':
            return render_template('mines.html', game=game)
        elif game['name'] == 'LIMBO':
            return render_template('limbo.html', game=game)
        elif game['name'] == 'AVIATOR':
            return render_template('aviator.html', game=game)
        return render_template('game.html', game=game)
    return redirect(url_for('games'))

@app.route('/promotions')
def promotions():
    return render_template('promotions.html')

@app.route('/affiliates')
def affiliates():
    return render_template('affiliates.html')

# Vercel requires app as variable
app = app

# For local development
if __name__ == '__main__':
    app.run(debug=True, port=5002)