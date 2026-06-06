# main.py

from lib import petri_net_task
from lib import simulator

net, transitions = petri_net_task.create_petrinet()
simulator.run_simulation(net, transitions, limit=20)
