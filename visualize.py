
import matplotlib.pyplot as plt

def plot(data, facilities, filename="outputs/coverage_map.png"):
    plt.figure()
    plt.scatter(data["x"], data["y"], c="blue")
    plt.scatter(data.loc[facilities,"x"], data.loc[facilities,"y"], c="red")
    plt.savefig(filename)
