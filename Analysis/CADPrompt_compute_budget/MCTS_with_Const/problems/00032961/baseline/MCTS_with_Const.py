import cadquery as cq

# Dimensions
length = 1.49973
width = 0.16071
thickness = 0.05357
hole_dia = 0.080357
radius = width / 2

# Create base profile: rectangle with semicircular ends
total_length = length
body_length = length - 2 * radius

# Start 2D sketch
wp = cq.Workplane("XY")

# Draw rectangle (without ends), centered
profile = (
    wp.moveTo(-body_length/2, -radius)
      .hLine(body_length)
      .threePointArc((body_length/2 + radius, 0), (body_length/2, radius))
      .hLine(-body_length)
      .threePointArc((-body_length/2 - radius, 0), (-body_length/2, -radius))
      .close()
)

# Extrude to thickness
solid = profile.extrude(thickness)

# Hole positions (centered on the semicircular ends)
hole_offset = (body_length/2 + radius)
hole_centers = [(-hole_offset, 0), (hole_offset, 0)]

# Drill holes
result = solid.faces("<Z").workplane(centerOption="CenterOfMass").pushPoints(hole_centers).hole(hole_dia)

result.val().exportStl("MCTS_with_Const.stl")