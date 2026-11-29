import cadquery as cq

large_cyl_diameter = 0.059646
large_cyl_height = 0.750036
small_cyl_diameter = large_cyl_diameter / 2
small_cyl_height = large_cyl_height * 5

# The selector '<=Z' is invalid, use '>', '<', 'Z', or '-Z'. Here we want the top face (max Z):
result = (
    cq.Workplane('XY')
    .circle(large_cyl_diameter / 2)
    .extrude(large_cyl_height)
    .faces('>Z')  # Corrected selector for top face
    .workplane()
    .circle(small_cyl_diameter / 2)
    .extrude(-small_cyl_height)
)

result.val().exportStl('CTP.stl')