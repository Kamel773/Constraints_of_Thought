import cadquery as cq

# Rectangle base parameters
rect_width = 1.30586
rect_height = 0.616516
# Triangle on top
tri_height = 1.25576 - rect_height
# Triangle cutout parameters
cut_base = 0.019678
cut_height = 0.101205
# Extrusion thickness
thickness = 0.023051
# Final transformation
final_center = (0.605354, -0.75, 0)

# Start a 2D sketch
sk = (
    cq.Sketch()
      # Rectangle base
      .rect(rect_width, rect_height)
      # Attach top isosceles triangle
      .polygon([
          (-rect_width/2, rect_height),
          (rect_width/2, rect_height),
          (0, rect_height + tri_height)
      ])
)

# Cut lower left triangle
sk = sk.face("outer").polygon([
    (-rect_width/2, 0),
    (-rect_width/2 + cut_base, 0),
    (-rect_width/2, cut_height)
], mode="s")

# Cut lower right triangle
sk = sk.face("outer").polygon([
    (rect_width/2, 0),
    (rect_width/2 - cut_base, 0),
    (rect_width/2, cut_height)
], mode="s")

# Extrude the 2D sketch
plate = (
    cq.Workplane("XY")
    .placeSketch(sk)
    .extrude(thickness)
)

# Rotate by -90 deg around Z and translate to desired center
final = (
    plate.rotate((0, 0, 0), (0, 0, 1), -90)
         .translate(final_center)
)

# Export to STL
final.val().exportStl("CoT.stl")
