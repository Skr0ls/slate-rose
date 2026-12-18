import java.time.LocalTime

data class Train(
    val number: String,
    val destination: String,
    val platform: Int,
    val scheduled: LocalTime,
    val delayMinutes: Long,
) {
    init {
        require(delayMinutes >= 0)
    }

    val expected: LocalTime
        get() = scheduled.plusMinutes(delayMinutes)

    val status: String
        get() = when (delayMinutes) {
            0L -> "On time"
            in 1L..14L -> "Delayed"
            else -> "Disrupted"
        }
}

fun main() {
    val train = Train(
        number = "NL204",
        destination = "Bergen",
        platform = 4,
        scheduled = LocalTime.of(18, 47),
        delayMinutes = 7,
    )

    check(train.expected == LocalTime.of(18, 54))
    check(train.status == "Delayed")
    check(train.copy(delayMinutes = 0).status == "On time")
    check(train.copy(delayMinutes = 15).status == "Disrupted")
    println("${train.number} to ${train.destination}")
    println("Platform ${train.platform} · ${train.status}")
    println("Expected ${train.expected}")
}
