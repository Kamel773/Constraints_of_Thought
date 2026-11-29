import cadquery as cq

plate_length = 1.5
plate_width = 0.413793
plate_height = 0.031034
cutout_length = (plate_length - 1.28276) / 2
cutout_width = plate_width - 0.31034
fillet_radius = 0.025

result = cq.Workplane('XY').rect(plate_length, plate_width).extrude(plate_height)

cutout1_pos_x = -(plate_length / 2) + (cutout_length / 2)
cutout2_pos_x = (plate_length / 2) - (cutout_length / 2)

def make_cutout():
    # Create a 2D rectangle, fillet the corners, then extrude
    wp = cq.Workplane('XY').rect(cutout_length, cutout_width)
    # Select all four corners (vertices)
    wp = wp.vertices().fillet(fillet_radius)  # Fillet the rectangle corners (2D)
    solid = wp.extrude(plate_height)
    return solid

cutout1 = make_cutout().translate((cutout1_pos_x, 0, 0))
cutout2 = make_cutout().translate((cutout2_pos_x, 0, 0)).mirror(mirrorPlane='YZ')

result = result.cut(cutout1).cut(cutout2)

result.val().exportStl('CTP.stl')