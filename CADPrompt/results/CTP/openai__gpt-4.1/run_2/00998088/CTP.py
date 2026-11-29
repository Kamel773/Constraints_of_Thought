import cadquery as cq

main_length = 1.5
main_width = 0.413793
main_height = 0.031034
cutout_length = (main_length - 1.28276) / 2
cutout_width = main_width - 0.31034
fillet_radius = 0.025

result = cq.Workplane('XY').box(main_length, main_width, main_height, centered=(True, True, False))

def make_cutout(xsign):
    # Position cutout at correct X
    cutout = (
        cq.Workplane('XY')
        .center(xsign * (main_length / 2 - cutout_length / 2), 0)
        .rect(cutout_length, cutout_width)
        .extrude(main_height)
        .faces('>Z')
        .edges()
        .fillet(fillet_radius)
    )
    return cutout

cutout1 = make_cutout(1)
cutout2 = make_cutout(-1)

result = result.cut(cutout1).cut(cutout2)

result.val().exportStl('CTP.stl')