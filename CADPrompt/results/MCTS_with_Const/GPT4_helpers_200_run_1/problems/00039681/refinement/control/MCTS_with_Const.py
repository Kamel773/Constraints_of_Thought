import cadquery as cq
outer_diameter = 1.0
height1 = 0.242143
height2 = 0.321568
hole_d1 = 0.332143
hole_d2 = 0.728571
total_height = height1 + height2
# Build pipe as two stacked hollow cylinders
result = (
    cq.Workplane("XY")
    .circle(outer_diameter/2).circle(hole_d1/2).extrude(height1)
    .faces(">Z").workplane()
    .circle(outer_diameter/2).circle(hole_d2/2).extrude(height2)
)
# Ensure the *upper* (larger) hole is cut through the upper segment only
# But the lower segment still needs the smaller hole
# Since both segments are already created as hollow tubes, no further cut is needed
# The extrusion order already ensures the correct stepped hole profile
# Assign the final model to 'result' and export
result.val().exportStl("MCTS_with_Const.stl")
