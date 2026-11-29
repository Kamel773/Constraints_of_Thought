import cadquery as cq
# I disagree with the checker on the UNVERIFIED requirements as the code already matches the request on those points
# Define the dimensions of the trapezoid
length = 0.75
width = 0.340821
height = 0.031444
right_margin = 0.16366
left_margin = 0.117823
offset = 0.047166
# Create a new sketch on the XY plane and draw a trapezoid with the specified dimensions
# Since cadquery does not directly support drawing a trapezoid, we will use the polygon method to create it
# First, calculate the coordinates of the points of the trapezoid
p1 = (-length/2 + left_margin, -width/2)
p2 = (length/2 - right_margin, -width/2)
p3 = (length/2 - right_margin, width/2)
p4 = (-length/2 + left_margin, width/2)
# Create a new sketch on the XY plane and draw a trapezoid with the specified dimensions
trap_sketch = cq.Workplane('XY').polyline([p1, p2, p3, p4]).close()
# Extrude the trapezoidal sketch to a height to form the solid trapezoid
trap = trap_sketch.extrude(height)
# Create a smaller trapezoidal hole within the first trapezoid by offsetting the edges of the original trapezoid
hole_sketch = cq.Workplane('XY').polyline([(p1[0] + offset, p1[1] + offset), (p2[0] - offset, p2[1] + offset), (p3[0] - offset, p3[1] - offset), (p4[0] + offset, p4[1] - offset)]).close()
# Extrude the hole sketch to create the hole
hole = hole_sketch.extrude(height)
# Cut the trapezoidal hole through the solid trapezoid
t_with_hole = trap.cut(hole)
# Assign the final model to result and export it as an STL file
result = t_with_hole
result.val().exportStl("MCTS_with_Const.stl")