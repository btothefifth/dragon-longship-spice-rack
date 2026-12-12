"""Quick fit check for both bottle formats and the horizontal hex sockets."""
from print_model import *
ring=lathe([(20.7,0),(22.82,0),(23.3,.51),(23.3,4.36),(22.72,4.98),(21.24,4.98),(20.7,4.31)],(0,0,0),X,Y,Z,120)
def rail(x):
    return slab([(x-1.51,0),(x+1.51,0),(x+1.51,5.49),(x+.96,6.04),(x-.96,6.04),(x-1.51,5.49)],24,(0,12,0),X,Z,-Y)
r1=rail(23.75);r2=rail(49.17)
floor=M.cube((26,23.2,1.22)).translate([23.72,-11.6,0])
walls=union([r1,r2]).translate([0,0,1.14])
tower=slab([(49,0),(62,0),(62,12.2),(60.9,13.3),(50.1,13.3),(49,12.2)],14,(0,7,0),X,Z,-Y)
sample=(union([ring,r1,r2,floor,walls,tower])-keys(62,0,6.65,True))
write(sample,'Fit-check',0)
