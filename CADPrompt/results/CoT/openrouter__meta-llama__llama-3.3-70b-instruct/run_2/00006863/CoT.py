from cadquery import cq

cq.Workplane
# Create a new CadQuery assembly is not needed as we can directly export the shape
# Create a rectangle centered at the origin in the XY plane
rect = cq.Workplane("XY").rect(0.66788, 0.75, centered=True)

# Extrude the rectangle with a height of 0.32847 units
extruded_rect = rect.extrude(0.32847)

# Save the result to an STL file
extruded_rect.val().exportStl("CoT.stl")