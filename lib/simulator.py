def run_simulation(net, transitions, limit=20):
    count = 0
    print("Initial net state:")
    print(net)

    # PNG of initial state
    net.draw("state_0_initial.png")
    print()

    while count < limit:
        enabled_list = []

        for t in transitions:
            try:
                transition = net.transition(t.name)
                for binding in transition.modes():   # IMPORTANT
                    enabled_list.append((transition, binding))
                    break
            except:
                pass

        if not enabled_list:
            print("No enabled transitions found, stopping.")
            break

        trans, binding = enabled_list[0]
        print(f"Firing {trans.name} with binding {binding}")
        trans.fire(binding)
        count += 1

        # PNG after each step
        net.draw(f"state_{count}_{trans.name}.png")

        print(f"After step {count}: {net}\n")

    print(f"Simulation completed after {count} steps")
