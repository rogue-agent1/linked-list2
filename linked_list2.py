#!/usr/bin/env python3
"""Linked list — singly linked with reverse, cycle detection, merge."""
import sys
class Node:
    def __init__(self, val, nxt=None): self.val=val; self.next=nxt
def from_list(arr):
    if not arr: return None
    head=Node(arr[0]); cur=head
    for v in arr[1:]: cur.next=Node(v); cur=cur.next
    return head
def to_list(head):
    r=[]; seen=set()
    while head and id(head) not in seen: r.append(head.val); seen.add(id(head)); head=head.next
    return r
def reverse(head):
    prev=None
    while head: nxt=head.next; head.next=prev; prev=head; head=nxt
    return prev
def has_cycle(head):
    slow=fast=head
    while fast and fast.next:
        slow=slow.next; fast=fast.next.next
        if slow is fast: return True
    return False
def merge_sorted(a, b):
    dummy=Node(0); cur=dummy
    while a and b:
        if a.val<=b.val: cur.next=a; a=a.next
        else: cur.next=b; b=b.next
        cur=cur.next
    cur.next=a or b; return dummy.next
def cli():
    a=from_list([1,3,5,7,9]); b=from_list([2,4,6,8])
    print(f"  List A: {to_list(a)}")
    print(f"  List B: {to_list(b)}")
    print(f"  Merged: {to_list(merge_sorted(a, b))}")
    c=from_list([1,2,3,4,5])
    print(f"  Reversed: {to_list(reverse(c))}")
    print(f"  Has cycle: {has_cycle(from_list([1,2,3]))}")
if __name__=="__main__": cli()
