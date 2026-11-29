import cadquery as cq

base_x = 0.440093
base_y = 0.143395
base_z = 0.143395
wall_height = 0.131228
outer_x = base_x
outer_y = base_y
inner_x = 0.382387
inner_y = 0.121321
fillet_r = 0.017381
dx = outer_x / 2 - 0.030417
dy = outer_y / 2 - 0.030417 + 0.001564
dz = (base_z + wall_height) / 2

result = (
    cq.Workplane('XY')
      .rect(base_x, base_y)
      .extrude(base_z)
      .faces('>Z').workplane()
      .rect(outer_x, outer_y)
      .rect(inner_x, inner_y)
      .cutBlind(wall_height)
)
# Select the edges on the top face (after the cut) and fillet them
result = result.faces('>Z').edges().fillet(fillet_r)

result = result.translate((dx, dy, dz))
result.val().exportStl('CoV.stl')