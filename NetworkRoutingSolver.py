#!/usr/bin/python3

from CS4412Graph import *
import time
import math

# Huge thanks to my friends who helped me understand better solutions to this algorithm problem
# and explaining to me each step of the way how the algorithm was supposed to function at each point,
# as my first solution to this problem result in hours of issues and eventual scrapping of the project.
# Still has "bugs" if they're truly are bugs, where certain number sequences can crash the
# program when selected.
class NetworkRoutingSolver:
    def __init__(self):
        pass

    def initializeNetwork(self, network):
        assert (type(network) == CS4412Graph)
        self.network = network

    # Searches for and presents the shortest path (used for the ui).
    def getShortestPath(self, destIndex):
        self.dest = destIndex
        node_set = self.network.getNodes()
        node_start = node_set[self.source]
        node_finish = node_set[self.dest]
        node_current = node_finish

        edges = []
        length_total = 0
        while node_current != node_start:
            for neighbor in node_current.prev.neighbors:
                if neighbor.dest == node_current:
                    edges.append((neighbor.src.loc, neighbor.dest.loc, '{:.0f}'.format(neighbor.length)))
                    length_total += neighbor.length
                    node_current = node_current.prev

        return {'cost': length_total, 'path': edges}

    def computeShortestPaths(self, srcIndex, use_heap=False):
        self.source = srcIndex
        t1 = time.time()

        # Lets the program know with form of priority queue it should be using for calculations.
        if use_heap == True: queue_selection = PriorityQueueHeap()
        else: queue_selection = PriorityQueueArray()

        # initiates the initial node set, so they have that they all start with no previous nodes to
        # one another and starts all distances at infinity. (has a time complexity of Big-O(n) where
        # n is the number of nodes in the graph).
        self.network.nodes[self.source].setDist(0)
        for node in self.network.getNodes():
            if node != self.network.nodes[self.source]: node.setDist(math.inf)
            node.setPrev(None)
            queue_selection.insert(node)

        # An implementation of Dijkstra's algorithm. Depending on the priority queue selected above, will
        # have either a time complexity of Big-O(v^2) for the array priority queue and Big-O((V+E)log(V))
        # for the heap priority queue.
        while queue_selection.is_empty() == False:
            node = queue_selection.pop_min()
            for neighbor in node.neighbors:
                if neighbor.dest.dist > (node.dist + neighbor.length):
                    queue_selection.decrease_key(neighbor.dest, node.dist + neighbor.length)
                    neighbor.dest.prev = node

        t2 = time.time()
        return (t2 - t1)

# My own implementation of an array priority queue that uses only what is
# necessary for the algorithm to function. Works surprisingly well.
class PriorityQueueArray:
    def __init__(self):
        self.queue = []

    def insert(self, node):
        self.queue.append(node)

    def pop_min(self):
        min_node = self.queue[0]
        for node in self.queue:
            if node.dist < min_node.dist: min_node = node
        self.queue.remove(min_node)
        return min_node

    def decrease_key(self, node, priority):
        node.setDist(priority)

    def is_empty(self):
        return len(self.queue) == 0


# Based upon some online references and friends suggestions. Still doesn't work sometimes
# when the starting node is 7 and the final node is 1 when in a graph of size 7. Not sure
# why this occurs or if there is a "natural" reason for this. I'm under the assumption
# that it is the programs way of reading these nodes in reverse and not finding a solution.
class PriorityQueueHeap:
    def __init__(self):
        self.heap = [0]
        self.node_map = {}

    def parent(self, i):
        return i // 2

    def left_child(self, i):
        return 2 * i

    def right_child(self, i):
        return (2 * i) + 1

    def swap(self, i, j):
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]

    def insert(self, node):
        self.heap.append(node)
        self.percolate_up(len(self.heap) - 1)
        self.update(len(self.heap) - 1)

    def decrease_key(self, node, priority):
        temp = node.dist
        node.setDist(priority)
        if priority < temp: self.percolate_up(self.node_map[node])

    def min_heapify(self, i):
        l_child = self.left_child(i)
        r_child = self.right_child(i)
        if r_child > len(self.heap) - 1: return l_child
        if self.heap[l_child].dist < self.heap[r_child].dist: return l_child
        return r_child

    def percolate_up(self, i):
        while self.parent(i) > 0:
            if self.heap[self.parent(i)].dist > self.heap[i].dist:
                self.swap(self.parent(i), i)
                self.update(i)
                self.update(self.parent(i))
            i = self.parent(i)

    def percolate_down(self, i):
        while self.left_child(i) <= len(self.heap) - 1:
            min_temp = self.min_heapify(i)
            if self.heap[i].dist > self.heap[min_temp].dist:
                self.swap(i, min_temp)
                self.update(i)
                self.update(min_temp)
            i = min_temp

    def pop_min(self):
        temp = self.heap[1]
        self.heap[1] = self.heap[len(self.heap) - 1]
        self.heap.pop()
        self.percolate_down(1)
        return temp

    def is_empty(self):
        return len(self.heap) - 1 == 0

    def update(self, i):
        self.node_map[self.heap[i]] = i
