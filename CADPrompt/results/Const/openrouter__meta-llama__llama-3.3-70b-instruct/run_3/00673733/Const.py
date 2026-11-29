from cadquery import cq

cylinder1_diameter = 0.249945
# Corrected variable name
summer_cylinder1_width = 0.75
cylinder1_height = 0.75
cylinder2_diameter = 0.249945
cylinder2_width = 0.75
cylinder2_height = 0.75
cylinder2_translation_z = 0.125404
final_translation_y = -0.75 / 2

def create_crescent_shape():
    # Create the first cylinder
    cylinder1 = cq.Workplane("XY").circle(cylinder1_diameter / 2).extrude(cylinder1_height)
    
    # Create the second cylinder with the same dimensions as the first
    cylinder2 = (cq.Workplane("XY")
                .circle(cylinder2_diameter / 2)
                .extrude(cylinder2_height)
                .translate((0, 0, cylinder2_translation_z)))
    
    # Subtract the second cylinder from the first to form a crescent shape
    crescent_shape = cylinder1.cut(cylinder2)
    
    # Translate the resulting crescent shape in the negative Y direction by half the width
    final_shape = crescent_shape.translate((0, final_translation_y, 0))
    
    return final_shape

final_shape = create_crescent_shape()
result = final_shape.val()
result.exportStl("Const.stl")