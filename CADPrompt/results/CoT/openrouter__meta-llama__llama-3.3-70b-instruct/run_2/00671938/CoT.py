from cadquery import cq

diameter = 0.419231
height = 0.75
radius = diameter / 2

cylinder1 = cq.Workplane('XY').circle(radius).extrude(height)
cylinder2 = cq.Workplane('XY').circle(radius).extrude(height)

cylinder1_val = cylinder1.val().translate(((-0.09259), (-0.022198), (height/2)))
cylinder2_val = cylinder2.val().translate(((0.082574), (0.01872), (height/2)))

# To export as a single STL file, you can use cq.Compound
compound = cylinder1_val + cylinder2_val
compound.export('CoT.stl')