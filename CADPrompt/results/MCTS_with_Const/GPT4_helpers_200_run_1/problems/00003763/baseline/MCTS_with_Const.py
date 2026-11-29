import cadquery as cq
# Dimensions
h1 = 0.248985  # Height of first cylinder
h2 = 0.220645  # Height of second cylinder
d1 = 0.192096  # Diameter of first cylinder
d2 = 0.13302   # Diameter of second cylinder
h3 = 0.070261  # Height of third cylinder
d3 = 0.250707  # Diameter of third cylinder
hole_d = 0.098666  # Diameter of central hole
total_height = h1 + h2 + h3  # 0.539891
# First cylinder, base at Z=0
def main():
    wp = cq.Workplane("XY")
    cyl1 = wp.circle(d1/2).extrude(h1)
    # Second cylinder, connects to base of first cylinder (underneath)
    cyl2 = wp.circle(d2/2).extrude(h2)
    cyl2 = cyl2.translate((0,0,-h2))
    # Third cylinder, connects to bottom of second cylinder (underneath)
    cyl3 = wp.circle(d3/2).extrude(h3)
    cyl3 = cyl3.translate((0,0,-h2-h3))
    # Union all
    assembly = cyl1.union(cyl2).union(cyl3)
    # Central hole runs through entire stack
    hole = wp.circle(hole_d/2).extrude(total_height)
    hole = hole.translate((0,0,-h2-h3))
    result = assembly.cut(hole)
    result.val().exportStl("MCTS_with_Const.stl")
    return result
result = main()