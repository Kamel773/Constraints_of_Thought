import cadquery as cq

base_length = 0.037173
triangle_height = 0.759401
wall_thickness = 0.015931

# Define the outer points of the triangle
outer_pts = [(0, 0), (base_length, 0), (0, triangle_height)]

# Create the outer profile of the triangle
profile = (
    cq.Workplane('XY')
    .polyline(outer_pts + [outer_pts[0]])
    .close()
    .offset2D(-wall_thickness)
)

# Extrude the profile to create the solid
result = profile.extrude(wall_thickness)

# Export as STL
result.val().exportStl('CTP.stl')