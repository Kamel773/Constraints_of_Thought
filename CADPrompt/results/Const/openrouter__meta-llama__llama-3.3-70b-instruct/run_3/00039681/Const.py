from cadquery import cq

diameter_1 = 0.332143
height_1 = 0.242143
diameter_2 = 0.728571
height_2 = 0.321568

cross_section_1 = cq.Workplane("XY").circle(diameter_1/2).extrude(height_1)
pipe_1 = cross_section_1

cross_section_2 = cq.Workplane("XY").circle(diameter_2/2).extrude(height_2)
pipe_2 = cross_section_2

combined_pipe = pipe_1.union(pipe_2.translate((0,0,height_1)))

result = combined_pipe.val()
result.exportStl("Const.stl")