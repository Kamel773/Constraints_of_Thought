import cadquery as cq

# Step 1: Define a rectangle in the XY plane centered at the origin
length = 0.66788
width = 0.75
height = 0.32847

# Create the 2D rectangle
rectangle = (
    cq.Workplane("XY")
    .center(0, 0)
    .rect(length, width, forConstruction=False)
)

# Step 2: Extrude the rectangle perpendicular to the XY plane (+Z)
solid = rectangle.extrude(height)

# Export the solid to STL
solid.val().exportStl("Const.stl")