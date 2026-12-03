// 2286A - Minutes Before the New Year
// https://codeforces.com/contest/2286/problem/A
// Submission 400581681 | Kotlin 1.7 | 218 ms, 5600 KB

import java.util.Scanner

fun main() {
    val scanner = Scanner(System.`in`)
    if (!scanner.hasNextInt()) return
    
    val t = scanner.nextInt()
    val output = StringBuilder()
    
    repeat(t) {
        val h = scanner.nextInt()
        val m = scanner.nextInt()
        
        val elapsedMinutes = h * 60 + m
        val remainingMinutes = 1440 - elapsedMinutes
        
        output.append(remainingMinutes).append('\n')
    }
    
    print(output)
}