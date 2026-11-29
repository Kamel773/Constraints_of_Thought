import cadquery as cq
# Orient cylinder along X-axis by creating on YZ plane and extruding along X
result = cq.Workplane('YZ').cylinder(height=1.5, radius=0.2204515, centered=True)
result = result.rotate((0,0,0), (0,1,0), 90)
# But since cylinder()'s axis on 'YZ' is along Z, we actually want to extrude along X directly
# So, the correct approach is to use Workplane('YZ').cylinder(height=1.5, radius=0.75)
# But we want the AXIS to be along X and height=0.440903, diameter=1.5
result = cq.Workplane('YZ').cylinder(height=0.440903, radius=0.75, centered=True)
result.val().exportStl('MCTS_with_Const.stl')