import cadquery as cq
# Step 1: Draw a circle with a diameter of 0.95 units on the base workplane
cylinder = cq.Workplane("XY").circle(0.95 / 2).extrude(0.475)
# Step 2: On the top face, draw a centered thin rectangle (width=0.76, length=0.7, height=0.0275)
rect_width = 0.76
rect_length = 0.7
rect_height = 0.0275  # The rectangle's "height" in 2D terms (thickness in Z)
rect_extrude = 0.0275  # The thin rectangle extrusion (height requested)
rect_raise = 0.475  # Raise the new workplane to the top of the cylinder

# Move to the top face and create a thin rectangle on it
rectangle = (
    cq.Workplane("XY")
    .workplane(offset=rect_raise)
    .center(0, 0)
    .rect(rect_width, rect_length)
    .extrude(rect_extrude)
)

# Step 3: Extrude this rectangle vertically to half the height of the cylinder (approx 0.2375 units)
# The request is: thin rectangle (height 0.0275) on top face, then extrude it vertically to 0.2375
# So, the rectangle should be a thin slab (0.0275 thick), and a "tab" is then extruded upwards from this slab to 0.2375 units above the top face.
# However, per the request, only the thin rectangle needs to be extruded to 0.2375 units (not a two-step slab+tab)
# So, create the thin rectangle and extrude it by 0.2375 units
rectangle = (
    cq.Workplane("XY")
    .workplane(offset=rect_raise)
    .center(0, 0)
    .rect(rect_width, rect_length)
    .extrude(0.2375)
)

# Combine the cylinder and the extruded rectangle
result = cylinder.union(rectangle)
# Export as STL
result.val().exportStl("MCTS_with_Const.stl")
