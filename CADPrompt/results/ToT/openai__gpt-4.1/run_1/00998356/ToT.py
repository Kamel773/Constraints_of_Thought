# CADQuery code to generate the specified triangular 3D object
import cadquery as cq
import math

# ---- Parameters ----
base_length = 1.19143
height = 0.85714
corner_radius = 0.094286
outer_round_diam = 0.214604
outer_round_radius = outer_round_diam / 2
hole_diam = 0.094286
extrude_height = 0.085714

def midpoint(p1, p2):
    return ((p1[0]+p2[0])/2, (p1[1]+p2[1])/2)

# Triangle base vertices (A, B), top vertex (C)
A = (-base_length/2, 0)
B = ( base_length/2, 0)
C = (0, height)

# Cutoff top edge: create a flat at the top, at height = height
flat_width = 0.2
flat_y = height
flat_left = (-flat_width/2, flat_y)
flat_right = (flat_width/2, flat_y)

# Positions for holes:
hole_offset = 0.11  # distance from each corner towards center for placing holes
# For bottom holes:
hole_A = (A[0] + (C[0]-A[0])*hole_offset/height, A[1] + (C[1]-A[1])*hole_offset/height)
hole_B = (B[0] + (C[0]-B[0])*hole_offset/height, B[1] + (C[1]-B[1])*hole_offset/height)
# For top flat, place at midpoint of flat
hole_C = ((flat_left[0]+flat_right[0])/2, flat_y - 0.03)

# ---- 2D Sketch for profile ----
# Instead of creating a Workplane and immediately calling .fillet(), we have to make sure there is a solid on the stack.
# The main solid comes only after extrusion, so we do any filleting and cuts after profile extrusion.
# So, we draw the triangle profile as a wire, extrude to solid, then apply fillets and cuts.

# Make triangle with flat top:
points = [A, B, flat_right, flat_left]
profile = (
    cq.Workplane("XY")
    .polyline(points)
    .close()
)

solid = profile.extrude(extrude_height)
# Now fillet the front 2 corners - we need to select the 2 vertical edges at the base
solid = solid.edges("|Z and (<Y or >Y)").fillet(corner_radius)

# Add holes near each corner (on the bottom face)
solid = (
    solid
    .faces("<Z")
    .workplane()
    .pushPoints([hole_A, hole_B, hole_C])
    .hole(hole_diam)
)

# ---- Additional features ----
# 1. Cut a rectangular section from the top flat edge
rect_cut_width = 0.11
rect_cut_height = 0.14
rect_cut = (
    cq.Workplane("XY")
    .rect(rect_cut_width, rect_cut_height)
    .extrude(extrude_height)
    .translate((0, flat_y-rect_cut_height/2, 0))
)
solid = solid.cut(rect_cut)

# 2. Cylindrical hole near base center - cut from bottom face
base_center_x = 0
base_center_y = 0.10  # slightly above base
solid = (
    solid
    .faces("<Z")
    .workplane()
    .center(base_center_x, base_center_y)
    .hole(hole_diam)
)

# ---- Export to STL ----
solid.val().exportStl("ToT.stl")