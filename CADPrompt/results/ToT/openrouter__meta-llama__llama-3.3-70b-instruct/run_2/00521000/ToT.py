from cadquery import cq

# Define the parameters
height = 0.010714
outer_diameter = 1.5
inner_diameter = outer_diameter - 0.342858
hole_diameter = 0.105429
radius = (outer_diameter / 2) - ((outer_diameter - inner_diameter) / 4)

# Create the ring
ring = (cq.Workplane("XY")
           .circle(outer_diameter / 2).extrude(height)
           .faces("<Z")
           .circle(inner_diameter / 2).cutThruAll())

# Create the holes
holes = (cq.Workplane("XY")
          .pushPoints([(radius, 0), (radius * (-0.5), radius * 0.8660254037844386), (radius * (-0.5), radius * -0.8660254037844386)])
          .circle(hole_diameter / 2).extrude(height))

# Cut the holes from the ring
result = ring.cut(holes)

# Rotate the result
result = result.rotate((0, 0, 0), (0, 0, 1), -90)

# Export the result as STL
result.val().exportStl("ToT.stl")