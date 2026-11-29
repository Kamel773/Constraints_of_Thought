from cadquery import cq

cq = cq
# Create a workplane at the origin
result = (cq.Workplane("XY")
    # Create a circle with an outer diameter of 1.5 units
   .circle(1.5 / 2)
    # Create a central hole with a reduced diameter
   .extrude(0.26068)
    # Subtract the central hole
    - (cq.Workplane("XY")
        # Calculate the radius for the central hole
       .circle((1.5 - 0.013033 * 2) / 2)
        # Extrude the central hole with the same height
       .extrude(0.26068))
    # Extrude along the y-axis
   .translate((0, 0, 0))
)
# Save the output as an STL file
result.val().exportStl("ToT.stl")