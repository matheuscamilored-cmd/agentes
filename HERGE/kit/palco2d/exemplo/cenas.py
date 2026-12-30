"""Episódio de exemplo do palco 2D: 3 cenas curtas. É o molde de um cenas.py: cada cena é uma função sNN(c, t, l)
(c = tela, t = tempo do vídeo, l = tempo da cena) e a lista CENAS diz quando cada uma começa."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from cena import *
X = Ep(__file__); DUR = X.DUR

def _sala(c): parede(c, '#6a5a9a', '#40356f', 1300, '#5a3f56'); quadro(c, 140, 320, 190, 230, cor='#caa04a', fn=pessoa_foto(VO, 'feliz', '#8fc3b9'))
def sala(c): fundo(c, 'ex', _sala, 1500, 2300, -210, -190, 1.)

def s00(c, t, l):  # a sala à noite, luz quente do abajur, a pessoa ouve algo
    mx, my, mr = mao_cam(l, .6); cam(c, 540 + mx, 940 + my, 1.06 + .03 * l, mr); sala(c); brilho(c, 160, 900, 620, '#ffb35a', .7)
    G(c, VOCE, 580, 1120, 1.12, l, rim=[('#ffcf7a', 11, 8, .75, 8), ('#8fa6ff', -10, 8, .5, 8)], e=ex('neutro', 'medo', ss(l, .6, 1.2)), look=(lp(0, .9, ss(l, .5, .9)), 0), yaw=lp(0, .35, ss(l, .6, 1.2)),
      be=dict(b=(-190, 494)), bd=dict(b=(190, 494)))
    vinheta(c, .6)

def s01(c, t, l):  # o vulto na porta: só olhos e o sorriso aparecem no escuro
    cam(c, 540, 900, 1.0 + .05 * l, 0); c.drawRect(skia.Rect.MakeXYWH(-300, -300, 1700, 2600), P(sh=grad(540, 900, 1100, ['#3a2f72', '#1a1440', '#08050f'], [0, .5, 1])))
    r = ss(l, 1.0, 1.9); MAL = pessoa(estilo='longo', cabelo='#07050f', pele='#8f9c98', roupa='#0b0816', larg=.9, manga=1., sinistro=dict(barba=0))  # sinistro liga o rosto que dá medo (nunca dict() vazio)
    G(c, MAL, 540, 1000, 1.2, l, rim=[('#ff3b46', 9, -6, .7, 9)], esc=lp(.96, .35, r), e=mau('neutro', .9), be=dict(b=(-190, 520), pose='garra'), bd=dict(b=(190, 520), pose='garra'))
    vinheta(c, .75)

def sseg(c, t, l):  # fim: chama para seguir, sem cartão parado
    cam(c, 540, 940, 1.1 + .02 * l, 0); sala(c); brilho(c, 160, 900, 620, '#ffb35a', .7)
    G(c, VOCE, 540, 1140, 1.12, l, rim=[('#ffcf7a', 11, 8, .75, 8)], e='prende', be=dict(b=(-190, 494)), bd=dict(b=(190, 494))); vinheta(c, .6); segue(c, l)

CENAS = [(0, s00), (X.ini('01') - .15, s01), (X.ini('02') - .15, sseg)]
def quadro_em(c, t, fi): X.quadro([(a, f) for a, f in CENAS], c, t, fi)
