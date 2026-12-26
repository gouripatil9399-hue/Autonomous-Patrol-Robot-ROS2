class WaypointManager:
  def_init_(self):
  self.waypoints=[
    (0.0,0.0,0.0),
    (2.0,0.0,1.57),
    (2.0,2.0,3.14),
    (0.0,2.0,-1.57)
  ]
  def get_waypoints(self):
    return self.waypoints
