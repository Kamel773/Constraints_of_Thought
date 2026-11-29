import cadquery as cq

# Parameters
diameter = 0.249945
width = 0.75
dz = 0.125404

# First cylinder (base)
cyl1 = cq.Workplane("XY").circle(diameter/2).extrude(width)

# Second cylinder (to subtract), shifted along Z-axis
cyl2 = cq.Workplane("XY").circle(diameter/2).extrude(width).translate((0, 0, dz))

# Crescent shape by subtraction
crescent = cyl1.cut(cyl2)

# Final translation: center along Y by moving -width/2 in Y
done = crescent.translate((0, -width/2, 0))

done.val().exportStl("ToT.stl")