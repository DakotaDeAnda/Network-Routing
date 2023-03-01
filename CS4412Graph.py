#!/usr/bin/python3

import math

class CS4412GraphEdge:
    def __init__( self, src_node, dest_node, edge_length ):
        self.src   = src_node
        self.dest  = dest_node
        self.length= edge_length

class CS4412GraphNode:
    def __init__( self, node_id, node_loc ):
        self.node_id = node_id
        self.loc = node_loc
        self.dist = math.inf
        self.neighbors = []
        self.prev = None

    def addEdge( self, neighborNode, weight ):
        self.neighbors.append( CS4412GraphEdge(self,neighborNode,weight) )

    def setDist(self, distance):
        self.dist = distance

    def setPrev(self, previous):
        self.prev = previous


class CS4412Graph:
    def __init__( self, nodeList, edgeList ):
        self.nodes    = []
        for i in range(len(nodeList)):
            self.nodes.append( CS4412GraphNode( i, nodeList[i] ) )

        for i in range(len(nodeList)):
            neighbors = edgeList[i]
            for n in neighbors:
                self.nodes[i].addEdge( self.nodes[n[0]], n[1] )

    def getNodes( self ):
        return self.nodes

