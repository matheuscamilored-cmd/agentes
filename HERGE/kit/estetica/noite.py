# noite.py (HERGÉ kit/estetica, v1.11): NOITE QUE NÃO É PRETA, do EP. 1 do O Rochedo (18/12/2026).
# Pinta o escuro por cima da cena e FURA onde tem luz (lanterna, janela, farol); onde fura, SOMA luz quente (o laranja
# do ícone), e um LED colorido pode somar luz sem furar. Mais: o facho visível (beam) e os fiapos que flutuam (motes)
# para a tela nunca ficar parada. Medido no EP. 1: K 0.86 + luz quente = 13% de segundos quase pretos (limite 15%,
# conferir.py luz).
import math, random
import cairo
from papel import rad, lin, glow

class Noite:
    K = 0.86                                   # escuro geral (o papel/pós já escurece mais um pouco)
    WARM = (1.0, 0.62, 0.30)                   # luz quente somada onde fura
    def __init__(self, W=1080, H=1920, a=0.82, col=(0.02, 0.03, 0.06)):
        self.W, self.H = W, H
        self.s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); self.c = cairo.Context(self.s)
        self.c.set_source_rgba(*col, a * self.K); self.c.paint(); self.c.set_operator(cairo.OPERATOR_DEST_OUT)
        self.lights = []
    def hole(self, x, y, r, a=1.0, sy=1.0, warm=0.26):
        """fura o escuro (luz redonda: lanterna apontada pra cá, janela, poste)"""
        if warm and a > 0.3 and r > 60: self.lights.append(('h', x, y, r, sy, a * warm))
        c = self.c; c.save(); c.translate(x, y); c.scale(1, sy)
        c.set_source(rad(c, 0, 0, 0, r, [(0, (0, 0, 0, a)), (0.5, (0, 0, 0, a * 0.7)), (1, (0, 0, 0, 0))])); c.arc(0, 0, r, 0, 2 * math.pi); c.fill(); c.restore()
    def cone(self, x, y, ang, L, half, a=1.0, warm=0.2):
        """fura em cone (o facho da lanterna)"""
        if warm: self.lights.append(('c', x, y, ang, L, half, a * warm))
        c = self.c; c.save(); c.translate(x, y); c.rotate(ang)
        c.move_to(0, 0); c.line_to(L, -L * math.tan(half)); c.line_to(L, L * math.tan(half)); c.close_path()
        c.set_source(rad(c, 0, 0, 0, L, [(0, (0, 0, 0, a)), (0.6, (0, 0, 0, a * 0.75)), (1, (0, 0, 0, 0))])); c.fill(); c.restore()
    def light(self, x, y, r, col=(0.9, 0.16, 0.08), k=0.3):
        """luz colorida somada SEM furar (o LED vermelho do rádio, brasa, tela de celular)"""
        self.lights.append(('l', x, y, r, col, k))
    def apply(self, c):
        self.s.flush(); c.save(); c.identity_matrix(); c.set_source_surface(self.s, 0, 0); c.paint()
        c.set_operator(cairo.OPERATOR_ADD); w = self.WARM
        for L in self.lights:
            c.save()
            if L[0] == 'l':
                _, x, y, r, col, k = L
                c.set_source(rad(c, x, y, 0, r, [(0, tuple(col) + (k,)), (0.3, tuple(col) + (k * 0.45,)), (1, tuple(col) + (0,))])); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
            elif L[0] == 'h':
                _, x, y, r, sy, k = L; c.translate(x, y); c.scale(1, sy)
                c.set_source(rad(c, 0, 0, 0, r * 0.85, [(0, w + (k,)), (0.45, w + (k * 0.5,)), (1, w + (0,))])); c.arc(0, 0, r * 0.85, 0, 2 * math.pi); c.fill()
            else:
                _, x, y, ang, Ln, half, k = L; c.translate(x, y); c.rotate(ang)
                c.move_to(0, 0); c.line_to(Ln, -Ln * math.tan(half)); c.line_to(Ln, Ln * math.tan(half)); c.close_path()
                c.set_source(rad(c, 0, 0, 0, Ln, [(0, w + (k,)), (0.6, w + (k * 0.6,)), (1, w + (0,))])); c.fill()
            c.restore()
        c.restore()

def beam(c, x, y, ang, L, half, col=(1.0, 0.88, 0.62), a=0.22):
    """o facho VISÍVEL no ar (poeira, chuvisco): desenhar DEPOIS do escuro"""
    c.save(); c.translate(x, y); c.rotate(ang)
    c.move_to(0, 0); c.line_to(L, -L * math.tan(half)); c.line_to(L, L * math.tan(half)); c.close_path()
    c.set_source(lin(c, 0, 0, L, 0, [(0, col + (a,)), (0.7, col + (a * 0.3,)), (1, col + (0,))])); c.fill(); c.restore()
    glow(c, x, y, 34, col, 0.9)

_MOTES = [(random.Random(k).uniform(0, 1080), random.Random(k + 50).uniform(0, 1920), random.Random(k + 99).uniform(60, 105),
           random.Random(k + 7).uniform(4.5, 7.0), random.Random(k + 3).uniform(0, 6.3)) for k in range(12)]
def motes(c, t, W=1080):
    """fiapos de papel/poeira subindo na frente de tudo: a tela NUNCA fica parada (conferir.py ritmo: trecho parado)"""
    c.save(); c.identity_matrix()
    for k, (x0, y0, v, r, ph) in enumerate(_MOTES):
        y = (y0 - v * t) % 2000 - 40; x = x0 + 26 * math.sin(t * 0.7 + ph)
        c.arc(x % W, y, r, 0, 2 * math.pi)
        c.set_source_rgba(0.95, 0.86, 0.66, 0.6) if k % 3 else c.set_source_rgba(0.94, 0.63, 0.29, 0.6)
        c.fill()
    c.restore()
