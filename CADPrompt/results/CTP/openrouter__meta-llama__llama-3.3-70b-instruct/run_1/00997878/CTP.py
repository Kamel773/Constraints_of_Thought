import cadquery as cq

def create_ctp():
    result = (cq.Workplane('XY')
                  .rect(0.448905, 0.75)
                  .extrude(-0.136861)
                  .faces('+Z')
                  .rect(0.328467, 0.229927)
                  .extrude(0.136861 + 0.000001, combine=False)
                  .translate((0.104015/2 + 0.229927/2, 0))
                  .rect(0.328467, 0.229927)
                  .extrude(0.136861 + 0.000001, combine=False)
                  .translate((-0.104015/2 - 0.229927/2, 0))
                  .rect(0.328467, 0.229927)
                  .cutThruAll())
    result.val().exportStl("CTP.stl")

create_ctp()