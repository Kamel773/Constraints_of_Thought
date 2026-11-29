import cadquery as cq

# Dimensions
total_width = 1.30586
rect_height = 0.616516
triangle_height = 1.25576 - rect_height  # height above rectangle
total_height = 1.25576  # overall height
plate_thickness = 0.023051

# Cutout triangle dimensions
cutout_base = 0.019678
cutout_height = 0.101205

# Start at (0,0)
sketch = (
    cq.Sketch()
    # Draw rectangle base
    .rect(total_width, rect_height, mode="a")
    # Attach isosceles triangle on top by constructing its polyline as a separate segment
    .segment((-total_width/2, rect_height/2), (0, rect_height/2 + triangle_height))
    .segment((0, rect_height/2 + triangle_height), (total_width/2, rect_height/2))
    .segment((total_width/2, rect_height/2), (-total_width/2, rect_height/2))
)

# Convert sketch to wires (no .toPending(), just .wires())
wire = sketch.wires()

# Make main face
result = cq.Workplane("XY").placeSketch(wire)

# Bottom left cutout triangle
bl_cut = (
    cq.Workplane("XY")
    .moveTo(-total_width/2, -rect_height/2)
    .polyline([
        (0, 0),
        (cutout_base, 0),
        (cutout_base/2, cutout_height),
        (0, 0)
    ])
    .close()
    .extrude(plate_thickness*2)  # make sure it cuts through
)

# Bottom right cutout triangle
br_cut = (
    cq.Workplane("XY")
    .moveTo(total_width/2, -rect_height/2)
    .polyline([
        (0, 0),
        (-cutout_base, 0),
        (-cutout_base/2, cutout_height),
        (0, 0)
    ])
    .close()
    .extrude(plate_thickness*2)
)

# Extrude the shape
solid = result.extrude(plate_thickness)

# Cut the corner triangles
solid = solid.cut(bl_cut).cut(br_cut)

# Rotate by -90 deg about Z, then translate center to (0.605354, -0.75, 0)
solid = (
    solid.rotate((0,0,0), (0,0,1), -90)
         .translate((0.605354, -0.75, 0))
)

# Export as STL
solid.val().exportStl("CoT.stl")
