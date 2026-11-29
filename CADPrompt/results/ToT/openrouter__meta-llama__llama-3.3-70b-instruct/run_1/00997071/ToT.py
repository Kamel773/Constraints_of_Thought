from cadquery import cq

# Create a new CADQuery assembly
# assembly = cq.Assembly()  # This line is not necessary for this script

# Sketch the main rectangle
main_rect = cq.Workplane("XY").rect(0.636792, 0.56638).extrude(0.099057)

# Sketch the two smaller rectangles
small_rect1 = cq.Workplane("XY").rect(0.113207, 0.141509).translate((0, 0.28319)).extrude(0.099057)
small_rect2 = cq.Workplane("XY").rect(0.113207, 0.141509).translate((0, -0.28319)).extrude(0.099057)

# Combine the sketches
combined_shape = main_rect.union(small_rect1).union(small_rect2)

# Cut a circular hole through the center of the extruded object
tot = combined_shape.faces("<Z").hole(0.318396 / 2)

tot.val().exportStl("ToT.stl")