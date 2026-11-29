import cadquery as cq

base_length = 0.037173
height = 0.759401
thickness = 0.015931
wall_thickness = min(base_length, height) / 10

# Define the outer triangle points
outer_pts = [
    (0, 0),
    (base_length, 0),
    (0, height)
]

# Define the inner triangle points
inner_pts = [
    (wall_thickness, wall_thickness),
    (base_length - wall_thickness, wall_thickness),
    (wall_thickness, height - wall_thickness)
]

# Create the face with a hole using workplane methods
result = (
    cq.Workplane('XY')
    .polyline(outer_pts + [outer_pts[0]]).close().extrude(thickness)
    .faces('>Z').workplane()
    .polyline(inner_pts + [inner_pts[0]]).close().cutBlind(-thickness)
)

# Export to STL
result.val().exportStl('CTP.stl')