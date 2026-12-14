class Solution(object):
    def sortList(self, head):
        vals, curr = [], head
        while curr:
            vals.append(curr.val)
            curr = curr.next
        vals.sort()
        curr = head
        for v in vals:
            curr.val, curr = v, curr.next
        return head
