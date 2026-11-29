from cadquery import cq

# Define the parameters
height = 0.010714
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858
hole_diameter = 0.105429
radius = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)

# Create the ring
ring = (cq.Workplane('XY')
       .circle(outer_diameter / 2).circle(inner_diameter / 2).extrude(height)
       )

# Create the holes
holes = (cq.Workplane('XY')
         .pushPoints([(radius, 0), (radius * (-0.5), radius * (3 ** 0.5 / 2)), (radius * (-0.5), radius * (-3 ** 0.5 / 2))])
         .circle(hole_diameter / 2).extrude(-height)
         )

# Subtract the holes from the ring and rotate the result
result = ring.cut(holes).rotate((0, 0, 0), (0, 0, 1), -90)

# Export the result to an STL file
result.val().exportStl("CoT.stl")