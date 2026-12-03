class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        if target == '0000':
            return 0
        
        visited = set(deadends)

        if '0000' in visited:
            return -1

        def get_next_states(current_state):

            next_states = []
            state_list = list(current_state)

            for i in range(4):
                original_digit = state_list[i]
                state_list[i] = '9' if original_digit == '0' else str(int(original_digit) - 1)
                next_states.append(''.join(state_list))

                state_list[i] = '0' if original_digit == '9' else str(int(original_digit) + 1)
                next_states.append(''.join(state_list))

                state_list[i] = original_digit
            
            return next_states



        queue = collections.deque(['0000'])

        visited.add('0000')
        steps = 0

        while queue:
            steps += 1

            for _ in range(len(queue)):
                current_state = queue.popleft()

                for next_state in get_next_states(current_state):

                    if next_state == target:
                        return steps
                    
                    if next_state not in visited:
                        queue.append(next_state)
                        visited.add(next_state)

        
        return -1