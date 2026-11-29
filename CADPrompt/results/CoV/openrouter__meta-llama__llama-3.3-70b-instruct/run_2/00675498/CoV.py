import cadquery as cq

# Create a rectangle
rect = cq.Workplane('XY').rect(0.75, 0.664347)

# Create a trapezoid
trap = (cq.Workplane('XY')
           .moveTo(0, 0.664347)
           .lineTo(0.75, 0.664347)
           .lineTo(0.75 - 0.562673, 0)
           .lineTo(0.75 - 0.280836, 0)
           .close())

# To union, both shapes need to be solids, so extrude them first
rect = rect.extrude(0.1)
trap = trap.extrude(0.1)

# Now union the two shapes
result = rect.union(trap)

# The issue arises from trying to extrude the result again. We can simply remove this line.

# Export to STL file
result.val().exportStl('CoV.stl')