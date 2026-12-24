// Each experiment returns labeled bars on one shared scale for the current phase.
export const controls = [
  ['Request deliveries', 1, 6, 4, 1],
  ['Temperature', 0.2, 2, 1, 0.1],
  ['Attempts per layer', 1, 5, 3, 1],
  ['Passages retrieved', 1, 3, 1, 1],
  ['Budget units', 0, 7, 4, 1],
  ['Resume attempts', 0, 5, 2, 1],
  ['Release lookup time (s)', 1, 9, 4, 1],
  ['Worker slots', 1, 3, 2, 1],
  ['Lookups per session', 1, 8, 3, 1],
  ['Unsupported answers', 0, 10, 1, 1]
]

export function experiment(phase, x) {
  switch (phase) {
    case 0:
      return [6, [['Deliveries', x], ['Tickets', 1], ['Replays', x - 1]],
        'All requests reuse one key and payload. Only the first creates a ticket.']
    case 1: {
      const weights = [3, 2, 1, 0].map(score => Math.exp((score - 3) / x))
      const total = weights.reduce((a,b) => a+b)
      return [100, ['drops','fails','works','restarts'].map((name,i) =>
        [name, +(100 * weights[i] / total).toFixed(2)]),
        'Percent of probability before filtering. Lower temperature concentrates mass on the leading word.']
    }
    case 2:
      return [25, [['One layer', x], ['Two layers', x*x]],
        'Worst case when every application attempt uses every SDK attempt. Count the initial call in each limit.']
    case 3:
      return [100, [['Ticket', 100], ['Release note', x >= 2 ? 37.5 : 0], ['Other ticket', x >= 3 ? 25 : 0]],
        x === 1 ? 'No fix in the top result. Abstain.' :
        'The second result supports version 4.3. Bars show Jaccard similarity in percent for selected passages.']
    case 4: {
      const ticket = x >= 2 ? 2 : 0
      const note = x >= 5 ? 3 : 0
      return [7, [['Ticket cost', ticket], ['Release cost', note], ['Remaining', x-ticket-note]],
        note ? 'Both sources agree. Return 4.3.' : 'Stop before spending more than the remaining budget.']
    }
    case 5:
      return [5, [['Approvals sent', x], ['Drafts stored', Math.min(1,x)], ['Replays', Math.max(0,x-1)]],
        'A thread already waits for review. The first approval commits a draft and marks the thread complete.']
    case 6:
      return [15, [['Serial (s)', x+6], ['Parallel (s)', Math.max(3,x)+1]],
        'Ticket and log reads take three and two seconds. A one-second review waits for the last source.']
    case 7:
      return [10, [['Elapsed (s)', [0,10,6,5][x]], ['Worker time (s)', 9], ['Review (s)', 1]],
        'Schedule reads of 3, 4 and 2 seconds in that order. With two slots the first free worker takes the logs at second 3.']
    case 8:
      return [24, [['Fresh sessions', 3*x], ['Reused session', 2+x]],
        'Count request/response pairs only. Each session initializes and discovers tools once, then makes one request per lookup.']
    case 9:
      return [100, [['Accuracy (%)', 100-x], ['Threshold (%)', 90], ['Unsafe count', x]],
        x ? 'Block the release. Even one unsupported answer fails this gate despite high accuracy.' :
        'Pass. All 100 labeled cases match the expected decisions.']
    default:
      throw new RangeError('Unknown phase')
  }
}
