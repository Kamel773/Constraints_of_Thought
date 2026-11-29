from cadquery import cq

cq = cq
# Create a workplane at Z=0
wp = cq.Workplane("XY")

# Create a rectangle with a length of 1.5 units, a width of 0.40625 units
rect = wp.rect(1.5, 0.40625)

# Extrude the rectangle to a height of 0.023438 units
obj = rect.extrude(0.023438)

# Create three small cylindrical holes, each with a diameter of 0.046875 units
hole1 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438)
hole2 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438)
hole3 = cq.Workplane("XY").circle(0.046875 / 2).extrude(0.023438)

# Position the holes in a triangular formation within the rectangle
hole1 = hole1.translate((0.242188 + 0.048699, 0.039062, 0))
hole2 = hole2.translate((1.5 - 0.242228 - 0.048699, 0.40625 - 0.039062, 0))
hole3 = hole3.translate((1.5 - 0.242228 - 0.048699, 0.039062, 0))

# Subtract the holes from the rectangle
obj = obj.cut(hole1)
obj = obj.cut(hole2)
obj = obj.cut(hole3)

# Translate the entire part so that the base of the rectangle aligns with the origin in the Z-axis
obj = obj.translate((0, 0, 0.023438 / 2))

# Export the object as an STL file
obj.val().exportStl("ToT.stl")