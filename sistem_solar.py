from ursina import *
import math
import random

app = Ursina()

# Configurare cameră și fundal
window.title = 'Explorator Sistem Solar'
window.color = color.black

# Text informativ
Text(text='Controale: W/A/S/D - Miscare, Mouse - Rotatie, SPACE - Accelerare, SHIFT - Boost', position=(-0.85, 0.45), origin=(0,0), scale=1, color=color.white)

# Soarele
sun = Entity(model='sphere', color=color.yellow, scale=10, position=(0,0,0))
PointLight(parent=sun, color=color.white)

# -------------------------------------------------
# AICI ESTE NAVA TA - MODIFICAT PENTRU FIGHTER_01
# -------------------------------------------------
try:
    # Încercăm să încărcăm modelul tău. 
    # I-am pus scale=0.5 (dacă e prea mare/mică modifici acest număr)
    # I-am pus rotație (180) pentru că multe modele sunt întoarse cu spatele
    player = Entity(model='Fighter_01.obj', color=color.lime, scale=0.5, rotation=(0,180,0), collider='box')
except:
    # Dacă tot nu găsește fișierul, face un cub ca să nu dea eroare
    print("Nu am gasit modelul Fighter_01.obj. Folosesc un cub.")
    player = Entity(model='cube', color=color.lime, scale=1, collider='box')

player.position = (20, 5, -20) # Te punem puțin mai departe de soare la început
player.speed = 15
mouse.locked = True 

# Camera o punem puțin mai în spatele și deasupra navei
camera.parent = player
camera.position = (0, 3, -10) 
camera.rotation = (10,0,0)

# Datele planetelor
planets_data = [
    ("Mercur", 15, color.light_gray, 0.8, 1.5),
    ("Venus", 22, color.orange, 1.5, 1.2),
    ("Pamant", 32, color.blue, 1.6, 1.0),
    ("Marte", 45, color.red, 1.2, 0.8),
    ("Jupiter", 70, color.rgb(200, 150, 100), 4.5, 0.4),
    ("Saturn", 95, color.gold, 3.8, 0.3),
    ("Uranus", 120, color.cyan, 2.5, 0.2),
    ("Neptun", 140, color.blue, 2.4, 0.1)
]

planets = []

# Creare Planete
for name, dist, col, s, speed in planets_data:
    planet = Entity(model='sphere', color=col, scale=s)
    label = Text(text=name, parent=planet, y=1.5, scale=5, billboard=True, color=color.white)
    
    planets.append({
        'entity': planet,
        'distance': dist,
        'speed': speed,
        'angle': random.randint(0, 360)
    })
    
    # Orbita vizuală
    orbit_points = []
    for i in range(120):
        theta = (i / 120) * 2 * math.pi
        x = dist * math.cos(theta)
        z = dist * math.sin(theta)
        orbit_points.append(Vec3(x, 0, z))
    Entity(model=Mesh(vertices=orbit_points, mode='line'), color=color.gray, alpha=0.5)

# Centura de asteroizi
asteroids = []
for i in range(300):
    dist = random.uniform(50, 60)
    angle = random.uniform(0, 2 * math.pi)
    x = dist * math.cos(angle)
    z = dist * math.sin(angle)
    y = random.uniform(-1, 1)
    asteroid = Entity(model='cube', color=color.dark_gray, scale=random.uniform(0.1, 0.4), position=(x,y,z))
    asteroids.append({'entity': asteroid, 'distance': dist, 'angle': angle, 'speed': 0.5})

def update():
    # Rotirea planetelor
    for p in planets:
        p['angle'] += p['speed'] * time.dt * 0.5
        p['entity'].x = math.cos(p['angle']) * p['distance']
        p['entity'].z = math.sin(p['angle']) * p['distance']
        p['entity'].rotation_y += 30 * time.dt

    # Rotirea asteroizilor
    for a in asteroids:
        a['angle'] += a['speed'] * time.dt * 0.2
        a['entity'].x = math.cos(a['angle']) * a['distance']
        a['entity'].z = math.sin(a['angle']) * a['distance']

    # CONTROALE NAVĂ
    # Rotatie cu mouse-ul
    player.rotation_y += mouse.velocity[0] * 80
    player.rotation_x -= mouse.velocity[1] * 80
    
    # Resetare rotatie X daca e prea mare (ca sa nu te dai peste cap infinit)
    player.rotation_z = 0 

    # Miscare W A S D
    speed_boost = 1
    if held_keys['shift']: speed_boost = 3
    
    if held_keys['w']: player.position += player.forward * time.dt * player.speed * speed_boost
    if held_keys['s']: player.position -= player.forward * time.dt * player.speed * speed_boost
    if held_keys['a']: player.position -= player.right * time.dt * player.speed * speed_boost
    if held_keys['d']: player.position += player.right * time.dt * player.speed * speed_boost
    
    # Urcare/Coborare cu Q si E
    if held_keys['q']: player.y -= time.dt * player.speed
    if held_keys['e']: player.y += time.dt * player.speed

    # Iesire cu ESC
    if held_keys['escape']: application.quit()

app.run()