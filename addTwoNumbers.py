class Solution(object):
    def addTwoNumbers(self, l1, l2):
    
        s1 = ""
        while l1:
            s1 = str(l1.val) + s1
            l1 = l1.next

        s2 = ""
        while l2:
            s2 = str(l2.val) + s2
            l2 = l2.next

        total = str(int(s1) + int(s2))

        head = None
        for ch in total:
            node = ListNode(int(ch))
            node.next = head
            head = node

        return head
        
