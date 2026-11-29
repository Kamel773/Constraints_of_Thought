import cadquery as cq

base_length = 1.5
base_width = 1.2
base_height = 0.147638
hollow_length = 0.975
hollow_width = 0.675
hollow_depth = 0.11811
second_length = 1.25274
second_width = 0.982742
second_height = 0.041339
third_length = 0.059055
third_width = 0.11811
third_height = 0.088583
third_offset_end = 0.390573
third_offset_side = 0.314204

# The 'center' argument is not supported by newer cadquery 'box' calls.
# By default, box() is centered, so we can just remove 'center=True'.

base = cq.Workplane('XY').box(base_length, base_width, base_height)
hollow = base.cut(
    cq.Workplane('XY')
      .center(0, 0)
      .transformed(offset=(0, 0, base_height/2 - hollow_depth/2))
      .box(hollow_length, hollow_width, hollow_depth)
)
second = hollow.union(
    cq.Workplane('XY')
      .transformed(offset=(0, 0, base_height/2 + second_height/2))
      .box(second_length, second_width, second_height)
)
x_offset = second_length/2 - third_offset_end - third_length/2
y_offset = second_width/2 - third_offset_side - third_width/2
z_offset = base_height + second_height + third_height/2
third1 = second.union(
    cq.Workplane('XY')
      .transformed(offset=(x_offset, y_offset, z_offset))
      .box(third_length, third_width, third_height)
)
third2 = third1.union(
    cq.Workplane('XY')
      .transformed(offset=(-x_offset, y_offset, z_offset))
      .box(third_length, third_width, third_height)
)
result = third2.translate((0, 0, base_height/2))
result.val().exportStl('CTP.stl')