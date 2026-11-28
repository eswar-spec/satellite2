import pgzrun
import random
TITLE="satellites"
HEIGHT=1009
WIDTH=1009
satellite_list=[]
nextsatellite=0
lines_list=[]
totalsatellites=8
for i in range(totalsatellites):
    Satellite=Actor("satellite")
    Satellite.x=random.randint(0,819)
    Satellite.y=random.randint(0,819)
    satellite_list.append(Satellite)



def draw():
    number=1
    for my in satellite_list:
        my.draw()
        screen.draw.text(str(number),(my.pos[0],my.pos[1]+15))
        number+=1

    #screen.draw.line(source,destination,color)
    for i in lines_list:
        screen.draw.line(i[0],i[1],color="white")
def update():
    pass

def on_mouse_down(pos):
    global nextsatellite ,lines_list
    if nextsatellite<totalsatellites:
        if satellite_list[nextsatellite].collidepoint(pos):
            if nextsatellite>0:
                lines_list.append((satellite_list[nextsatellite-1].pos,satellite_list[nextsatellite].pos))
            nextsatellite+=1
        else:
           lines_list=[]  
           nextsatellite=0


pgzrun.go()