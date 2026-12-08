"""Complete the two Lab 12 TODOs. Keep inputs unchanged."""


def floyd_warshall(weights):
    """Return all-pairs distances, or None if a negative cycle exists."""
    n = len(weights)
    distance = []
    for row in weights:
        distance.append(row[:])

    for k in range(n):
        for i in range(n):
            for j in range(n):
                candidate = distance[i][k] + distance[k][j]
                if candidate < distance[i][j]:
                    distance[i][j] = candidate

    for v in range(n):
        if distance[v][v] < 0:
            return None

    return distance


def edit_distance(a, b):
    """Return the minimum number of insertions, deletions, and substitutions."""
    m = len(a)
    n = len(b)
    dp = []
    for i in range(m + 1):
        dp.append([0] * (n + 1))

    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            cost = 1
            if a[i - 1] == b[j - 1]:
                cost = 0
            delete_cost = dp[i - 1][j] + 1
            insert_cost = dp[i][j - 1] + 1
            replace_cost = dp[i - 1][j - 1] + cost
            dp[i][j] = min(delete_cost, insert_cost, replace_cost)

    return dp[m][n]


if __name__ == "__main__":
    from lab_checks import check_dp

    raise SystemExit(check_dp(floyd_warshall, edit_distance))
